import tempfile
import unittest
from unittest.mock import AsyncMock
from pathlib import Path
from datetime import datetime, timedelta
from aiohttp.test_utils import TestClient, TestServer
from service import VN, Monitor, create_app, parse_prices

class Tests(unittest.IsolatedAsyncioTestCase):
    def setUp(self):
        root=tempfile.TemporaryDirectory()
        self.addCleanup(root.cleanup)
        self.path=Path(root.name)/"state.json"
        self.m=Monitor(self.path)
        self.m.send=AsyncMock(return_value=True)
        self.now=datetime(2026,12,30,10,0,tzinfo=VN)

    async def test_session(self):
        m=self.m
        m.get=AsyncMock()
        await m.check(self.now)
        m.update("zepp",{"TCB":[18000,19000]})
        for time in [self.now.replace(hour=h) for h in (8,12,15,20)]+[self.now+timedelta(days=3)]:
            await m.check(time)
        m.get.assert_not_called()
        self.assertFalse(parse_prices([{"sym":"TCB","lastPrice":0,"r":18.2,"lot":20}],"TCB"))

    async def test_hit(self):
        m=self.m
        m.update("zepp",{"TCB":[18000,19000]})
        p=19
        async def prices(url):
            if "ssi.com" in url:return {"data":{"stockSymbol":"TCB","tradingDate":"20261230","matchedPrice":19000}}
            return [{"sym":"TCB","lastPrice":p,"lot":30}]
        m.get=prices
        await m.check(self.now)
        self.assertIn("≥ 19.000",m.send.await_args.args[0])
        fresh=Monitor(self.path)
        fresh.get=prices
        fresh.send=m.send
        await fresh.check(self.now+timedelta(seconds=5))
        self.assertEqual(m.send.await_count,1)
        p=18.3
        await fresh.check(self.now+timedelta(seconds=10))
        p=18
        await fresh.check(self.now+timedelta(seconds=15))
        self.assertIn("≤ 18.000",m.send.await_args.args[0])
        self.assertEqual(m.send.await_count,2)
        p=19
        await fresh.check(self.now+timedelta(seconds=20))
        self.assertEqual(m.send.await_count,2)
        await fresh.check(self.now+timedelta(minutes=6))
        self.assertEqual(m.send.await_count,3)
        await fresh.check(self.now+timedelta(days=1))
        self.assertEqual(m.send.await_count,3)
        fresh.update("zepp",{})
        self.assertFalse(fresh.rules())

    async def test_authorization_and_schema(self):
        app=create_app("owner",self.m)
        async with TestClient(TestServer(app)) as c:
            url="/api/zepp"
            h={"Tailscale-User-Login":"owner"}
            self.assertEqual((await c.get("/api/status")).status,403)
            self.assertEqual((await c.post(url,headers=h,json={})).status,403)
            h["X-Jungle"]="1"
            for bad in [{"VCB":[44000,0,700]},{"TCB":{"qty":33}},{"FPT":[50000,45000]},{"VCB":[0,False]},{"BAD/X":[0,100]},["VCB"]]:
                self.assertEqual((await c.post(url,headers=h,json=bad)).status,400)
            self.assertEqual((await c.post(url,headers=h,json={"VCB":[44000,0]})).status,200)
            self.assertEqual((await c.post("/api/web",headers=h,json={"TCB":[18000,0]})).status,200)
            self.assertEqual(len(self.m.rules()),2)
            self.assertEqual((await c.post(url,headers=h,json={})).status,200)
            self.assertEqual(self.m.rules(),{"TCB":[18000,0]})
            self.m.send.assert_not_called()
            self.assertEqual((await c.post("/api/test",headers=h,json={})).status,200)
            self.m.send.assert_awaited_once()

if __name__=="__main__":unittest.main()
