"""Private, single-owner price alert relay. Bind only to loopback behind Tailscale Serve."""
import asyncio
import json
import os
from datetime import datetime, timezone, timedelta
from pathlib import Path
import re
import time
from aiohttp import web, ClientSession, ClientTimeout

VN = timezone(timedelta(hours=7))
VPS = "https://bgapidatafeed.vps.com.vn/getliststockdata/"
SSI = "https://iboard-query.ssi.com.vn/stock/"
ROOT = Path(__file__).resolve().parent
STATE = Path.home() / ".local/state/jungle-alerts/state.json"


def now_vn():
    return datetime.now(VN)


def session(t):
    minute = t.hour*60 + t.minute
    return t.weekday() < 5 and (540 <= minute < 690 or 780 <= minute < 900)


def validate(data):
    if not isinstance(data, dict) or len(data) > 50:
        raise ValueError
    for k, pair in data.items():
        if (not re.fullmatch("[A-Z0-9]{3,5}", k) or not isinstance(pair, list) or len(pair)!=2
            or not all(type(v) is int and 0 <= v <= 10**9 for v in pair)
            or not any(pair) or (pair[1] and pair[0]>=pair[1])):
            raise ValueError
    return data


def zone(price, pair):
    lo,hi=pair
    return 1 if hi and price>=hi else -1 if lo and price<=lo else 0


def dong(v):
    return f"{v:,}".replace(",",".")+" đ"


def parse_prices(rows, keys):
    out={}
    if not isinstance(rows,list):
        return out
    for r in rows:
        try:
            if r["sym"] not in keys or float(r.get("lot",0))<=0:
                continue
            p=round(float(r["lastPrice"])*1000)
            if 0<p<=10**9:
                out[r["sym"]]=p
        except (ValueError,KeyError,AttributeError,TypeError,OverflowError):
            continue
    return out


class Monitor:
    def __init__(self,path=STATE):
        self.path=path
        self.data=json.loads(path.read_text()) if path.exists() else {"zepp":{},"web":{},"last":{}}
        self.prices={}
        self.checked=None
        self.health="Chưa chạy"
        self.rev=0
        self.last_test=0
        self.dates={}

    def save(self):
        self.path.parent.mkdir(parents=True,mode=0o700,exist_ok=True)
        tmp=self.path.with_suffix(".tmp")
        tmp.write_text(json.dumps(self.data))
        tmp.chmod(0o600)
        tmp.replace(self.path)

    def rules(self):
        # Zepp takes priority for duplicate symbols.
        return {**self.data["web"],**self.data["zepp"]}

    def update(self,src,data):
        valid=validate(data)
        if len(set(self.data["web" if src=="zepp" else "zepp"]) | set(valid))>50:
            raise ValueError
        old=self.rules()
        self.data[src]=valid
        new=self.rules()
        for k in list(self.data["last"]):
            if new.get(k)!=old.get(k):
                del self.data["last"][k]
        self.rev+=1
        self.data["updated"]=now_vn().strftime("%H:%M:%S · %d/%m")
        self.save()

    async def send(self,text):
        url="https://api.telegram.org/bot"+os.environ["TELEGRAM_BOT_TOKEN"]+"/sendMessage"
        try:
            async with self.client.post(url,json={"chat_id":int(os.environ["ALLOWED_USER_IDS"]),
                   "text":text,"disable_notification":False},allow_redirects=False) as r:
                return r.status==200 and (await r.json()).get("ok") is True
        except Exception:
            return False

    async def get(self,url):
        try:
            async with self.client.get(url,allow_redirects=False) as r:
                if r.status==200:
                    return await r.json(content_type=None)
        except Exception:
            pass
        return None

    async def today(self,k,day):
        if self.dates.get(k)==day:
            return True
        result=await self.get(SSI+k)
        d=(result or {}).get("data") if isinstance(result,dict) else None
        if isinstance(d,dict) and d.get("stockSymbol")==k and str(d.get("tradingDate"))==day and (d.get("matchedPrice") or 0)>0:
            self.dates[k]=day
            return True
        return False

    async def check(self,t):
        rules=self.rules()
        if not rules or not session(t):
            self.health="Ngoài phiên" if rules else "Chưa đặt ngưỡng"
            return
        rev=self.rev
        prices=parse_prices(await self.get(VPS+",".join(sorted(rules))),rules)
        if rev!=self.rev:return
        self.checked=t.strftime("%H:%M:%S · %d/%m")
        self.prices=prices
        self.health=f"Đã nhận giá {len(prices)}/{len(rules)} mã" if prices else "Đang chờ giá khớp"
        day=t.strftime("%Y%m%d")
        previous=self.data["last"]
        dirty=False
        pending={}
        for k,p in prices.items():
            z=zone(p,rules[k])
            old=previous.get(k,{})
            if not z:
                if old.get("zone"):
                    previous[k]={**old,"zone":0}
                    dirty=True
                continue
            if old.get("day")==day and z==old.get("zone"):
                continue
            if t.timestamp()-old.get(str(z),0)<300:
                continue
            pending[k]=z
        if dirty:self.save()
        if not pending:return
        checks=await asyncio.gather(*(self.today(k,day) for k in pending))
        if rev!=self.rev:return
        hits={k:pending[k] for k,verified in zip(pending,checks) if verified}
        if not hits:
            self.health="Chờ xác nhận ngày giao dịch"
            return
        lines=["Jungle Stock · "+t.strftime("%H:%M:%S %d/%m")]
        for k,z in hits.items():
            threshold=rules[k][1 if z>0 else 0]
            lines.append(f"{k}  {dong(prices[k])} {'≥' if z>0 else '≤'} {dong(threshold)}")
        if not await self.send("\n".join(lines)):
            self.health="Telegram chưa nhận tin"
            return
        for k,z in hits.items():
            if self.rules().get(k)==rules[k]:
                previous[k]={**previous.get(k,{}),"zone":z,"day":day,str(z):t.timestamp()}
        self.data["notified"]=self.checked
        self.save()

    async def worker(self,app):
        async with ClientSession(timeout=ClientTimeout(total=5),trust_env=False) as self.client:
            async def poll():
                while True:
                    started=time.monotonic()
                    try:
                        await self.check(now_vn())
                    except Exception:
                        self.health="Đang thử lại"
                    delay=30 if self.health in ("Telegram chưa nhận tin","Đang thử lại") else 5
                    await asyncio.sleep(max(1,delay-(time.monotonic()-started)))
            task=asyncio.create_task(poll())
            yield
            task.cancel()
            await asyncio.gather(task,return_exceptions=True)


def create_app(owner,monitor):
    @web.middleware
    async def guard(request,handler):
        if not owner or request.headers.get("Tailscale-User-Login")!=owner:
            raise web.HTTPForbidden()
        if request.method=="POST" and (request.headers.get("X-Jungle")!="1" or request.content_type!="application/json"):
            raise web.HTTPForbidden()
        resp=await handler(request)
        resp.headers.update({"Cache-Control":"no-store","X-Frame-Options":"DENY","X-Content-Type-Options":"nosniff",
        "Content-Security-Policy":"default-src 'self'; style-src 'unsafe-inline'; script-src 'self'; frame-ancestors 'none'; base-uri 'none'"})
        return resp

    app=web.Application(middlewares=[guard],client_max_size=8192)
    async def static(request):
        return web.FileResponse(ROOT/("index.html" if request.path=="/" else "client.js"))
    async def status(request):
        return web.json_response({**{k:v for k,v in monitor.data.items() if k!="last"},
                "health":monitor.health,"checked":monitor.checked,"session":session(now_vn())})
    async def post(request):
        try:
            data=await request.json()
            src=request.match_info["src"]
            if src=="test":
                if data!={} or time.monotonic()-monitor.last_test<60:raise web.HTTPTooManyRequests()
                monitor.last_test=time.monotonic()
                ok=await monitor.send("Jungle Stock · Thử thông báo\nĐã kết nối máy chủ cảnh báo.")
                return web.json_response({"ok":ok},status=200 if ok else 502)
            monitor.update(src,data)
            return web.json_response({"ok":True,"count":len(data)})
        except (ValueError,TypeError,UnicodeError):
            raise web.HTTPBadRequest()
    app.router.add_get("/",static)
    app.router.add_get("/client.js",static)
    app.router.add_get("/api/status",status)
    app.router.add_post("/api/{src:zepp|web|test}",post)
    return app


if __name__=="__main__":
    os.umask(0o077)
    assert int(os.environ["ALLOWED_USER_IDS"])>0 and os.environ["TELEGRAM_BOT_TOKEN"]
    monitor=Monitor()
    app=create_app(os.environ["JUNGLE_OWNER"],monitor)
    app.cleanup_ctx.append(monitor.worker)
    web.run_app(app,host="127.0.0.1",port=8792,access_log=None)
