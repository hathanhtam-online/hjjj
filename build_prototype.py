from pathlib import Path
import zipfile

root = Path("the_spike_private_mod_source")
(root / "assets").mkdir(parents=True, exist_ok=True)

files = {
    "index.html": r"""<!doctype html>
<html lang="vi">
<head>
  <meta charset="utf-8">
  <meta name="viewport" content="width=device-width, initial-scale=1">
  <title>THE SPIKE PRIVATE MOD — Prototype</title>
  <link rel="stylesheet" href="style.css">
</head>
<body>
  <header class="topbar">
    <div>
      <p class="eyebrow">PRIVATE MOD • SOURCE PROTOTYPE</p>
      <h1>THE SPIKE <span>PRIVATE MOD</span></h1>
    </div>
    <div class="wallet">
      <span>🏐 <b id="balls">500000</b></span>
      <span>🎟 Nhân vật: <b id="charTickets">0</b></span>
      <span>🎫 Skin: <b id="skinTickets">0</b></span>
    </div>
  </header>

  <main>
    <section class="hero panel">
      <div>
        <p class="eyebrow">BẢN MÃ NGUỒN GIAO DIỆN</p>
        <h2>Chào mừng trở lại sân đấu</h2>
        <p>Prototype giao diện và logic cơ bản để đội phát triển tiếp tục tích hợp.</p>
        <div class="notice">Đây chưa phải APK và chưa kết nối máy chủ online/PvP.</div>
      </div>
      <div class="hero-ball">🏐</div>
    </section>

    <nav class="tabs" aria-label="Điều hướng">
      <button class="tab active" data-tab="gacha">Gacha</button>
      <button class="tab" data-tab="roster">Nhân vật</button>
      <button class="tab" data-tab="codes">Giftcode</button>
      <button class="tab" data-tab="profile">Hồ sơ</button>
    </nav>

    <section id="gacha" class="page active">
      <div class="section-heading">
        <div><p class="eyebrow">SUMMON</p><h2>Gacha nhân vật</h2></div>
        <span class="pill">Tỷ lệ S+ demo: 50%</span>
      </div>
      <div class="cards two">
        <article class="panel gacha-card">
          <div class="big-icon">🏐</div>
          <h3>Quay 1 lần</h3>
          <p>50 bóng • +1 vé đổi nhân vật</p>
          <button id="pullOne" class="primary">Quay 1 lần</button>
        </article>
        <article class="panel gacha-card">
          <div class="big-icon">🎁</div>
          <h3>Quay 10 lần</h3>
          <p>500 bóng • +10 vé đổi nhân vật</p>
          <button id="pullTen" class="primary">Quay 10 lần</button>
        </article>
      </div>

      <div class="section-heading">
        <div><p class="eyebrow">SKIN SUMMON</p><h2>Gacha Skin</h2></div>
        <span class="pill">Tỷ lệ skin demo: 50%</span>
      </div>
      <div class="cards two">
        <article class="panel gacha-card">
          <div class="big-icon">🎫</div>
          <h3>Skin x1</h3>
          <p>1 vé Gacha Skin</p>
          <button id="skinOne" class="secondary">Quay skin x1</button>
        </article>
        <article class="panel gacha-card">
          <div class="big-icon">✨</div>
          <h3>Skin x10</h3>
          <p>10 vé Gacha Skin</p>
          <button id="skinTen" class="secondary">Quay skin x10</button>
        </article>
      </div>

      <div class="panel result-panel">
        <h3>Kết quả gần đây</h3>
        <ul id="results"><li>Chưa có lượt quay nào.</li></ul>
      </div>
    </section>

    <section id="roster" class="page">
      <div class="section-heading">
        <div><p class="eyebrow">PLAYERS</p><h2>Danh sách nhân vật</h2></div>
      </div>
      <div id="characters" class="character-grid"></div>
    </section>

    <section id="codes" class="page">
      <div class="section-heading">
        <div><p class="eyebrow">REDEEM</p><h2>Nhập Giftcode</h2></div>
      </div>
      <div class="panel code-panel">
        <label for="codeInput">Mã quà tặng</label>
        <div class="input-row">
          <input id="codeInput" placeholder="Nhập giftcode..." autocomplete="off">
          <button id="redeem" class="primary">Đổi</button>
        </div>
        <p class="muted">Mã demo: <b>SPIKE2026</b>, <b>FREEBALLS</b>, <b>SKINFREE</b>. Lưu trên thiết bị hiện tại.</p>
        <p id="codeMessage" role="status"></p>
      </div>
    </section>

    <section id="profile" class="page">
      <div class="section-heading">
        <div><p class="eyebrow">ACCOUNT</p><h2>Hồ sơ người chơi</h2></div>
      </div>
      <div class="panel profile-panel">
        <div class="avatar" id="avatarPreview">🏐</div>
        <div>
          <h3 id="playerName">Player</h3>
          <p class="muted">Hồ sơ prototype</p>
          <label class="upload">Chọn ảnh đại diện<input id="avatarFile" type="file" accept="image/*"></label>
        </div>
      </div>
      <div class="panel">
        <h3>Dữ liệu lưu cục bộ</h3>
        <p class="muted">Tiến trình demo được lưu bằng localStorage của trình duyệt. Không đồng bộ giữa các thiết bị.</p>
        <button id="reset" class="danger">Đặt lại dữ liệu demo</button>
      </div>
    </section>
  </main>

  <footer>THE SPIKE PRIVATE MOD • Fan-made prototype source. Không phải sản phẩm chính thức.</footer>
  <script src="app.js"></script>
</body>
</html>
""",
    "style.css": r""":root {
  --bg: #0b1020;
  --panel: #151d33;
  --panel2: #1c2945;
  --text: #f4f6ff;
  --muted: #aab5d0;
  --accent: #63e6be;
  --blue: #75a7ff;
  --line: #2c3b5e;
  --danger: #ff6b6b;
}
* { box-sizing: border-box; }
body {
  margin: 0;
  background: radial-gradient(circle at 80% 0%, #1b3155 0, transparent 35%), var(--bg);
  color: var(--text);
  font: 16px/1.5 system-ui, -apple-system, Segoe UI, sans-serif;
}
.topbar, main, footer { max-width: 1050px; margin: auto; padding: 22px; }
.topbar { display: flex; align-items: center; justify-content: space-between; gap: 18px; flex-wrap: wrap; }
.eyebrow { font-size: 11px; letter-spacing: 2px; color: var(--accent); font-weight: 800; margin: 0 0 5px; }
h1 { font-size: clamp(22px, 4vw, 34px); margin: 0; letter-spacing: 1px; }
h1 span { color: var(--accent); }
h2 { font-size: 25px; margin: 0 0 8px; }
h3 { margin: 8px 0; }
.wallet { display: flex; gap: 10px; flex-wrap: wrap; justify-content: flex-end; }
.wallet span, .pill {
  background: var(--panel2);
  border: 1px solid var(--line);
  padding: 8px 12px;
  border-radius: 30px;
  font-size: 13px;
}
.panel {
  background: linear-gradient(145deg, var(--panel), #111a2d);
  border: 1px solid var(--line);
  border-radius: 18px;
  padding: 20px;
  box-shadow: 0 12px 30px #0003;
  margin-bottom: 18px;
}
.hero { display: flex; justify-content: space-between; align-items: center; min-height: 180px; gap: 16px; overflow: hidden; }
.hero p, .muted { color: var(--muted); }
.hero-ball { font-size: 86px; filter: drop-shadow(0 12px 14px #0008); }
.notice { display: inline-block; background: #4a351c; color: #ffd58a; padding: 8px 12px; border-radius: 9px; font-size: 12px; }

.tabs { display: flex; gap: 8px; margin: 18px 0; flex-wrap: wrap; }
.tab {
  background: var(--panel2);
  color: var(--text);
  border: 1px solid var(--line);
  padding: 10px 18px;
  border-radius: 12px;
  cursor: pointer;
  font-weight: 600;
}
.tab.active { background: var(--accent); color: #08131d; border-color: var(--accent); }
.page { display: none; }
.page.active { display: block; }

.section-heading { display: flex; justify-content: space-between; align-items: flex-end; margin: 20px 0 12px; gap: 12px; flex-wrap: wrap; }
.cards.two { display: grid; grid-template-columns: repeat(auto-fit, minmax(260px, 1fr)); gap: 16px; }
.gacha-card { text-align: center; }
.big-icon { font-size: 42px; margin-bottom: 6px; }

button.primary, button.secondary, button.danger, .upload {
  border: none;
  border-radius: 10px;
  padding: 10px 18px;
  font-weight: 700;
  cursor: pointer;
  display: inline-block;
}
button.primary { background: var(--accent); color: #08131d; }
button.secondary { background: var(--blue); color: #08131d; }
button.danger { background: var(--danger); color: #fff; }
.upload { background: var(--panel2); color: var(--text); border: 1px solid var(--line); font-size: 14px; }
.upload input { display: none; }

.result-panel ul { list-style: none; padding: 0; margin: 10px 0 0; display: grid; gap: 8px; }
.result-panel li { background: var(--panel2); padding: 10px 12px; border-radius: 10px; border: 1px solid var(--line); }

.character-grid { display: grid; grid-template-columns: repeat(auto-fill, minmax(210px, 1fr)); gap: 14px; }
.char-card { background: var(--panel); border: 1px solid var(--line); border-radius: 14px; padding: 16px; }
.char-card .rank { display: inline-block; font-size: 12px; font-weight: 800; padding: 2px 8px; border-radius: 6px; background: var(--panel2); color: var(--accent); }

.input-row { display: flex; gap: 10px; margin-top: 8px; flex-wrap: wrap; }
input[type="text"], #codeInput {
  flex: 1;
  min-width: 200px;
  padding: 10px 12px;
  border-radius: 10px;
  border: 1px solid var(--line);
  background: #0d1426;
  color: var(--text);
  font-size: 15px;
}
.profile-panel { display: flex; align-items: center; gap: 18px; flex-wrap: wrap; }
.avatar {
  width: 78px;
  height: 78px;
  border-radius: 50%;
  background: var(--panel2);
  border: 2px solid var(--accent);
  display: grid;
  place-items: center;
  font-size: 36px;
  overflow: hidden;
}
.avatar img { width: 100%; height: 100%; object-fit: cover; }
footer { text-align: center; color: var(--muted); font-size: 13px; border-top: 1px solid var(--line); margin-top: 24px; }
""",
    "app.js": r"""const STORAGE_KEY = "the_spike_private_mod_state_v1";

const DEFAULT_STATE = {
  balls: 500000,
  charTickets: 0,
  skinTickets: 10,
  results: [],
  owned: { "Siwoo": 1 },
  redeemedCodes: [],
  avatarDataUrl: null
};

const CHARACTER_POOL = [
  { name: "Nishikawa", rank: "S+", role: "WS" },
  { name: "Ryuhyeon", rank: "S+", role: "WS" },
  { name: "Yongsub", rank: "S", role: "WS" },
  { name: "Jaehyun", rank: "S", role: "WS" },
  { name: "Sanghyeon", rank: "S", role: "MB" },
  { name: "Sohee", rank: "S", role: "SE" },
  { name: "Siwoo", rank: "A+", role: "WS" },
  { name: "Heeseong", rank: "A", role: "MB" }
];

const SKIN_POOL = [
  "Thunder Nishikawa Skin",
  "Crimson Ryuhyeon Skin",
  "Neon Yongsub Skin",
  "Midnight Sohee Skin",
  "Classic Team Jersey"
];

const GIFTCODES = {
  SPIKE2026: { balls: 5000, charTickets: 5, skinTickets: 5 },
  FREEBALLS: { balls: 10000, charTickets: 0, skinTickets: 0 },
  SKINFREE: { balls: 0, charTickets: 0, skinTickets: 10 }
};

function loadState() {
  try {
    const raw = localStorage.getItem(STORAGE_KEY);
    return raw ? { ...DEFAULT_STATE, ...JSON.parse(raw) } : structuredClone(DEFAULT_STATE);
  } catch {
    return structuredClone(DEFAULT_STATE);
  }
}

let state = loadState();

function saveState() {
  localStorage.setItem(STORAGE_KEY, JSON.stringify(state));
}

function render() {
  document.getElementById("balls").textContent = state.balls.toLocaleString("vi-VN");
  document.getElementById("charTickets").textContent = state.charTickets;
  document.getElementById("skinTickets").textContent = state.skinTickets;

  const resultsEl = document.getElementById("results");
  if (!state.results.length) {
    resultsEl.innerHTML = "<li>Chưa có lượt quay nào.</li>";
  } else {
    resultsEl.innerHTML = state.results.slice(0, 12).map(item => `<li>${item}</li>`).join("");
  }

  const charsEl = document.getElementById("characters");
  charsEl.innerHTML = CHARACTER_POOL.map(c => {
    const count = state.owned[c.name] || 0;
    return `
      <div class="char-card">
        <span class="rank">${c.rank} • ${c.role}</span>
        <h3>${c.name}</h3>
        <p class="muted">${count > 0 ? `Đã sở hữu (x${count})` : "Chưa sở hữu"}</p>
      </div>
    `;
  }).join("");

  const avatarEl = document.getElementById("avatarPreview");
  avatarEl.innerHTML = state.avatarDataUrl
    ? `<img src="${state.avatarDataUrl}" alt="Avatar">`
    : "🏐";
}

function pullCharacters(times) {
  const cost = times * 50;
  if (state.balls < cost) {
    alert("Không đủ bóng để quay!");
    return;
  }
  state.balls -= cost;
  state.charTickets += times;

  for (let i = 0; i < times; i++) {
    const isSPlus = Math.random() < 0.5;
    const pool = isSPlus
      ? CHARACTER_POOL.filter(c => c.rank === "S+")
      : CHARACTER_POOL.filter(c => c.rank !== "S+");
    const picked = pool[Math.floor(Math.random() * pool.length)];
    state.owned[picked.name] = (state.owned[picked.name] || 0) + 1;
    state.results.unshift(`[Nhân vật] ${picked.rank} ${picked.name} (${picked.role})`);
  }
  saveState();
  render();
}

function pullSkins(times) {
  if (state.skinTickets < times) {
    alert("Không đủ vé Gacha Skin!");
    return;
  }
  state.skinTickets -= times;

  for (let i = 0; i < times; i++) {
    const wonSkin = Math.random() < 0.5;
    const picked = wonSkin
      ? SKIN_POOL[Math.floor(Math.random() * (SKIN_POOL.length - 1))]
      : "Mảnh trang phục (Demo)";
    state.results.unshift(`[Skin] ${picked}`);
  }
  saveState();
  render();
}

// Chuyển tab
document.querySelectorAll(".tab").forEach(btn => {
  btn.addEventListener("click", () => {
    document.querySelectorAll(".tab").forEach(b => b.classList.remove("active"));
    document.querySelectorAll(".page").forEach(p => p.classList.remove("active"));
    btn.classList.add("active");
    document.getElementById(btn.dataset.tab).classList.add("active");
  });
});

document.getElementById("pullOne").addEventListener("click", () => pullCharacters(1));
document.getElementById("pullTen").addEventListener("click", () => pullCharacters(10));
document.getElementById("skinOne").addEventListener("click", () => pullSkins(1));
document.getElementById("skinTen").addEventListener("click", () => pullSkins(10));

document.getElementById("redeem").addEventListener("click", () => {
  const input = document.getElementById("codeInput");
  const msg = document.getElementById("codeMessage");
  const code = input.value.trim().toUpperCase();

  if (!code) {
    msg.textContent = "Vui lòng nhập giftcode.";
    return;
  }
  if (!GIFTCODES[code]) {
    msg.textContent = "Mã không hợp lệ.";
    return;
  }
  if (state.redeemedCodes.includes(code)) {
    msg.textContent = "Mã này đã được sử dụng.";
    return;
  }

  const reward = GIFTCODES[code];
  state.balls += reward.balls;
  state.charTickets += reward.charTickets;
  state.skinTickets += reward.skinTickets;
  state.redeemedCodes.push(code);
  input.value = "";
  msg.textContent = `Đổi thành công ${code}: +${reward.balls} bóng, +${reward.charTickets} vé NV, +${reward.skinTickets} vé Skin.`;
  saveState();
  render();
});

document.getElementById("avatarFile").addEventListener("change", (e) => {
  const file = e.target.files?.[0];
  if (!file) return;
  const reader = new FileReader();
  reader.onload = () => {
    state.avatarDataUrl = reader.result;
    saveState();
    render();
  };
  reader.readAsDataURL(file);
});

document.getElementById("reset").addEventListener("click", () => {
  localStorage.removeItem(STORAGE_KEY);
  state = structuredClone(DEFAULT_STATE);
  document.getElementById("codeMessage").textContent = "";
  render();
});

render();
"""
}

# Ghi tất cả file vào thư mục
for name, content in files.items():
    (root / name).write_text(content, encoding="utf-8")

# Đóng gói thành file zip
zip_path = Path("the_spike_private_mod_source.zip")
with zipfile.ZipFile(zip_path, "w", zipfile.ZIP_DEFLATED) as zf:
    for path in root.rglob("*"):
        if path.is_file():
            zf.write(path, path.relative_to(root.parent))

print(f"Đã tạo thư mục: {root.resolve()}")
print(f"Đã đóng gói ZIP: {zip_path.resolve()}")
