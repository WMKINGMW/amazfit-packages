const $ = (id) => document.getElementById(id);
let latest, timer;
function notice(text) {
  clearTimeout(timer);
  $("note").textContent = text;
  timer = setTimeout(() => ($("note").textContent = ""), 5500);
}
async function call(route, body) {
  const res = await fetch(
    "/api/" + route,
    body
      ? {
          method: "POST",
          headers: { "Content-Type": "application/json", "X-Jungle": "1" },
          body: JSON.stringify(body),
        }
      : {},
  );
  if (!res.ok)
    throw Error(
      res.status === 429
        ? "Chờ 60 giây trước khi gửi lại."
        : "Chưa thực hiện được. Kiểm tra kết nối và ngưỡng.",
    );
  return res.json();
}
async function load() {
  latest = await call("status");
  const { web, zepp, checked, health, notified } = latest;
  $("status").textContent = health;
  $("time").textContent =
    (checked
      ? "Lần kiểm tra gần nhất " + checked
      : "Máy chủ tự theo dõi khi có ngưỡng trong phiên.") +
    (notified ? " · Lần báo " + notified : "");
  const keys = Object.keys({ ...web, ...zepp });
  $("total").textContent = keys.length + " / 50 mã";
  $("list").replaceChildren();
  if (!keys.length)
    $("list").innerHTML =
      "<p>Chưa có mã. Thêm bên dưới hoặc đồng bộ từ Zepp.</p>";
  for (const k of keys) {
    const [lo, hi] = zepp[k] || web[k],
      el = document.createElement("div");
    el.className = "row line";
    const caption = document.createElement("div");
    const limits = [
      lo ? "≤ " + lo.toLocaleString("vi-VN") + " đ" : "",
      hi ? "≥ " + hi.toLocaleString("vi-VN") + " đ" : "",
    ].filter(Boolean);
    caption.innerHTML = "<b></b><br><small></small>";
    caption.firstChild.textContent = k + " · " + (zepp[k] ? "Zepp" : "Web");
    caption.lastChild.textContent = limits.join("   /   ");
    el.append(caption);
    if (web[k]) {
      const btn = document.createElement("button");
      btn.className = "alt";
      btn.textContent = "Xóa web";
      btn.onclick = async () => {
        if (!confirm("Xóa ngưỡng web của " + k + "?")) return;
        const copy = { ...web };
        delete copy[k];
        await update(copy);
      };
      el.append(btn);
    }
    $("list").append(el);
  }
}
async function update(data) {
  try {
    await call("web", data);
    await load();
    notice("Đã cập nhật cảnh báo.");
    $("form").reset();
  } catch (e) {
    notice(e.message);
  }
}
$("form").onsubmit = async (e) => {
  e.preventDefault();
  if (!latest) return;
  const k = $("symbol").value.toUpperCase(),
    pair = [+$("lo").value, +$("hi").value];
  if (latest.zepp[k])
    return notice("Mã này đang đồng bộ. Hãy sửa ngưỡng trong Zepp.");
  if (!pair.some(Boolean) || (pair[1] && pair[0] >= pair[1]))
    return notice("Cần ít nhất một ngưỡng. Giá dưới phải nhỏ hơn giá trên.");
  await update({ ...latest.web, [k]: pair });
};
$("address").value = location.origin;
$("copy").onclick = async () => {
  try {
    await navigator.clipboard.writeText(location.origin);
    notice("Đã sao chép địa chỉ.");
  } catch {
    $("address").select();
  }
};
$("test").onclick = async () => {
  try {
    await call("test", {});
    notice("Telegram đã nhận tin thử.");
  } catch (e) {
    notice(e.message);
  }
};
$("reload").onclick = () => load().catch((e) => notice(e.message));
$("reload").click();
