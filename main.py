import json
import streamlit as st
import streamlit.components.v1 as components

st.set_page_config(page_title="Galar Region - Classic Pokemon Style", layout="centered")

# 1. 기존 게임 로직의 가라르 지방 전체 맵 데이터
GALAR_MAPS = {
    "Postwick": [
        [1, 1, 1, 2, 1, 1, 1],
        [1, 0, 0, 0, 0, 0, 1],
        [1, 0, 1, 0, 1, 0, 1],
        [1, 0, 0, 3, 3, 0, 1],
        [1, 1, 1, 1, 1, 1, 1],
    ],
    "Wedgehurst": [
        [1, 1, 1, 2, 1, 1, 1, 1, 1],
        [1, 0, 0, 0, 0, 0, 0, 0, 1],
        [1, 0, 1, 0, 1, 1, 1, 0, 1],
        [1, 0, 0, 0, 0, 0, 0, 0, 1],
        [1, 0, 1, 0, 0, 0, 0, 0, 1],
        [1, 0, 0, 0, 0, 0, 0, 0, 1],
        [1, 1, 1, 2, 1, 1, 1, 1, 1],
    ],
    "Motostoke": [
        [1, 1, 1, 1, 1, 2, 1, 1, 1, 1, 1],
        [1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1],
        [1, 0, 1, 1, 0, 1, 0, 1, 1, 0, 1],
        [1, 0, 1, 1, 0, 1, 0, 1, 1, 0, 1],
        [1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1],
        [1, 1, 1, 1, 0, 1, 0, 1, 1, 1, 1],
        [1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1],
        [1, 0, 1, 0, 0, 0, 0, 0, 1, 0, 1],
        [1, 1, 1, 1, 1, 2, 1, 1, 1, 1, 1],
    ],
    "Turffield": [
        [1, 1, 1, 1, 1, 1, 1, 1, 1],
        [1, 0, 0, 0, 1, 1, 1, 0, 1],
        [1, 0, 0, 0, 0, 0, 0, 0, 1],
        [2, 0, 1, 0, 0, 0, 1, 0, 2],
        [1, 0, 1, 0, 0, 0, 1, 0, 1],
        [1, 0, 0, 3, 3, 3, 0, 0, 1],
        [1, 1, 1, 1, 1, 1, 1, 1, 1],
    ],
    "Hulbury": [
        [1, 1, 1, 2, 1, 1, 1, 1, 1],
        [1, 0, 0, 0, 0, 0, 1, 1, 1],
        [1, 0, 1, 0, 0, 0, 1, 1, 1],
        [2, 0, 0, 0, 0, 0, 0, 0, 2],
        [1, 0, 1, 0, 0, 0, 1, 1, 1],
        [1, 0, 0, 0, 0, 0, 1, 1, 1],
        [1, 1, 1, 1, 1, 1, 1, 1, 1],
    ],
    "Hammerlocke": [
        [1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1],
        [1, 0, 0, 0, 1, 1, 1, 0, 0, 0, 1],
        [1, 0, 0, 0, 1, 1, 1, 0, 0, 0, 1],
        [2, 0, 0, 0, 0, 0, 0, 0, 0, 0, 2],
        [1, 0, 1, 0, 0, 0, 0, 0, 1, 0, 1],
        [1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1],
        [1, 1, 1, 1, 1, 2, 1, 1, 1, 1, 1],
    ],
    "Stow_on_Side": [
        [1, 1, 1, 2, 1, 1, 1, 1, 1],
        [1, 0, 0, 0, 0, 0, 0, 0, 1],
        [1, 0, 1, 1, 0, 0, 1, 0, 1],
        [1, 0, 0, 0, 0, 0, 0, 0, 2],
        [1, 0, 1, 0, 1, 0, 1, 0, 1],
        [1, 0, 0, 0, 0, 0, 0, 0, 1],
        [1, 1, 1, 1, 1, 1, 1, 1, 1],
    ],
    "Ballonlea": [
        [1, 1, 1, 1, 1, 1, 1],
        [1, 0, 0, 0, 0, 0, 1],
        [1, 0, 1, 1, 1, 0, 1],
        [1, 0, 0, 0, 0, 0, 1],
        [1, 0, 1, 0, 1, 0, 1],
        [1, 0, 0, 0, 0, 0, 1],
        [1, 1, 1, 2, 1, 1, 1],
    ],
    "Circhester": [
        [1, 1, 1, 1, 1, 1, 1, 1, 1],
        [1, 0, 0, 0, 1, 1, 0, 0, 1],
        [1, 0, 0, 0, 1, 1, 0, 0, 1],
        [2, 0, 0, 0, 0, 0, 0, 0, 2],
        [1, 0, 1, 1, 0, 1, 1, 0, 1],
        [1, 0, 0, 0, 0, 0, 0, 0, 1],
        [1, 1, 1, 1, 1, 1, 1, 1, 1],
    ],
    "Spikemuth": [
        [1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1],
        [1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1],
        [2, 0, 1, 0, 1, 0, 1, 0, 1, 0, 2],
        [1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1],
        [1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1],
    ],
    "Wyndon": [
        [1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1],
        [1, 0, 0, 0, 1, 1, 1, 0, 0, 0, 1],
        [1, 0, 0, 0, 1, 1, 1, 0, 0, 0, 1],
        [1, 0, 1, 0, 0, 0, 0, 0, 1, 0, 1],
        [1, 0, 1, 0, 0, 0, 0, 0, 1, 0, 1],
        [1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1],
        [1, 0, 1, 1, 0, 0, 0, 1, 1, 0, 1],
        [1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1],
        [1, 1, 1, 1, 1, 2, 1, 1, 1, 1, 1],
    ],
}

# 2. 기존 게임 로직의 워프 목적지 매핑 테이블
WARP_DESTINATIONS = {
    ("Postwick", 3, 0): ("Wedgehurst", 3, 5),
    ("Wedgehurst", 3, 6): ("Postwick", 3, 1),
    ("Wedgehurst", 3, 0): ("Motostoke", 5, 7),
    ("Motostoke", 5, 8): ("Wedgehurst", 3, 1),
    ("Motostoke", 5, 0): ("Turffield", 1, 3),
    ("Turffield", 0, 3): ("Motostoke", 5, 1),
    ("Turffield", 8, 3): ("Hulbury", 1, 3),
    ("Hulbury", 0, 3): ("Turffield", 7, 3),
    ("Hulbury", 3, 0): ("Hammerlocke", 5, 5),
    ("Hammerlocke", 5, 6): ("Hulbury", 3, 1),
    ("Hammerlocke", 0, 3): ("Stow_on_Side", 7, 3),
    ("Stow_on_Side", 8, 3): ("Hammerlocke", 1, 3),
    ("Stow_on_Side", 3, 0): ("Ballonlea", 3, 5),
    ("Ballonlea", 3, 6): ("Stow_on_Side", 3, 1),
    ("Hammerlocke", 10, 3): ("Circhester", 1, 3),
    ("Circhester", 0, 3): ("Hammerlocke", 9, 3),
    ("Circhester", 8, 3): ("Spikemuth", 1, 2),
    ("Spikemuth", 0, 2): ("Circhester", 7, 3),
    ("Spikemuth", 10, 2): ("Wyndon", 5, 7),
    ("Wyndon", 5, 8): ("Spikemuth", 9, 2),
}

# JS 처리를 위해 데이터 직렬화
maps_json = json.dumps(GALAR_MAPS)
warps_json = json.dumps(
    {f"{k[0]},{k[1]},{k[2]}": {"map": v[0], "x": v[1], "y": v[2]} for k, v in WARP_DESTINATIONS.items()}
)

# 3. Canvas 그래픽 + 대화창 UI 엔진 코딩
pokemon_canvas_app = f"""
<!DOCTYPE html>
<html>
<head>
<style>
  body {{
    background-color: #111;
    color: white;
    font-family: 'Malgun Gothic', 'Dotum', sans-serif;
    display: flex;
    flex-direction: column;
    align-items: center;
    justify-content: center;
    margin: 0;
    padding: 10px;
  }}
  #game-card {{
    background: #222;
    border: 3px solid #444;
    border-radius: 12px;
    padding: 15px;
    box-shadow: 0 10px 25px rgba(0,0,0,0.7);
    display: flex;
    flex-direction: column;
    align-items: center;
  }}
  #canvas-container {{
    position: relative;
    border: 3px solid #111;
    border-radius: 6px;
    overflow: hidden;
    background: #000;
  }}
  canvas {{
    display: block;
  }}
  /* 포켓몬 전통 대화창 스타일 (이미지 2 스타일) */
  #dialogue-box {{
    width: 480px;
    min-height: 75px;
    background: #f8f8f8;
    border: 4px solid #505050;
    outline: 2px solid #ffffff;
    border-radius: 6px;
    margin-top: 12px;
    padding: 12px 16px;
    box-sizing: border-box;
    display: flex;
    justify-content: space-between;
    align-items: center;
    color: #222;
    font-size: 16px;
    font-weight: bold;
    box-shadow: inset 0 0 5px rgba(0,0,0,0.1);
  }}
  #dialogue-text {{
    line-height: 1.4;
    word-break: keep-all;
  }}
  .key-badge {{
    font-size: 11px;
    background: #444;
    color: #fff;
    padding: 3px 6px;
    border-radius: 4px;
  }}
  .controls-guide {{
    margin-top: 10px;
    font-size: 12px;
    color: #aaa;
  }}
</style>
</head>
<body>

<div id="game-card">
  <div id="canvas-container">
    <canvas id="gameCanvas"></canvas>
  </div>

  <div id="dialogue-box">
    <span id="dialogue-text">여기는 Postwick 마을입니다.</span>
    <span class="key-badge">Z: 조사</span>
  </div>

  <div class="controls-guide">
    🎮 이동: 방향키 / WASD &nbsp;|&nbsp; 🔍 조사/대화: Z
  </div>
</div>

<script>
const galarMaps = {maps_json};
const warpDestinations = {warps_json};

let currentMap = "Postwick";
let player = {{ x: 3, y: 3, facing: 'down' }};

const TILE_SIZE = 36;
const canvas = document.getElementById("gameCanvas");
const ctx = canvas.getContext("2d");
const dialogueText = document.getElementById("dialogue-text");

function resizeCanvas() {{
  const grid = galarMaps[currentMap];
  canvas.width = grid[0].length * TILE_SIZE;
  canvas.height = grid.length * TILE_SIZE;
}}

// 타일 렌더링 (도트 포켓몬 맵 스타일)
function drawTile(tile, x, y) {{
  let px = x * TILE_SIZE;
  let py = y * TILE_SIZE;

  if (tile === 0) {{
    // 🟩 0: 이동 가능한 평지 / 흙길
    ctx.fillStyle = "#e5d3b3";
    ctx.fillRect(px, py, TILE_SIZE, TILE_SIZE);
    ctx.fillStyle = "#d8c4a0";
    ctx.fillRect(px + 2, py + 2, 4, 4);
    ctx.fillRect(px + 20, py + 18, 4, 4);
  }} else if (tile === 1) {{
    // 🏢 1: 건물 / 바위 / 울타리 / 나무 (벽)
    ctx.fillStyle = "#2d5a27";
    ctx.fillRect(px, py, TILE_SIZE, TILE_SIZE);
    // 침엽수 모양 디테일
    ctx.fillStyle = "#1b3e17";
    ctx.beginPath();
    ctx.moveTo(px + 18, py + 4);
    ctx.lineTo(px + 6, py + 30);
    ctx.lineTo(px + 30, py + 30);
    ctx.fill();
  }} else if (tile === 2) {{
    // 🚪 2: 워프 게이트 / 게이트하우스 출구
    ctx.fillStyle = "#8c6d58";
    ctx.fillRect(px, py, TILE_SIZE, TILE_SIZE);
    ctx.fillStyle = "#3498db";
    ctx.fillRect(px + 6, py + 6, TILE_SIZE - 12, TILE_SIZE - 12);
  }} else if (tile === 3) {{
    // 🌾 3: 풀숲 (야생 포켓몬 인카운터 구역)
    ctx.fillStyle = "#7ec850";
    ctx.fillRect(px, py, TILE_SIZE, TILE_SIZE);
    // 풀잎 결 표현
    ctx.fillStyle = "#388e3c";
    for(let i = 0; i < 3; i++) {{
      ctx.fillRect(px + 6 + i*10, py + 8, 4, 18);
      ctx.fillRect(px + 10 + i*10, py + 14, 4, 14);
    }}
  }}
}}

// 트레이너(플레이어) 렌더링
function drawPlayer() {{
  let px = player.x * TILE_SIZE;
  let py = player.y * TILE_SIZE;

  // 빨간 모자 트레이너 캐릭터
  ctx.fillStyle = "#e74c3c"; // Red Cap
  ctx.beginPath();
  ctx.arc(px + 18, py + 14, 10, 0, Math.PI * 2);
  ctx.fill();

  // 얼굴
  ctx.fillStyle = "#ffdbac";
  ctx.fillRect(px + 12, py + 14, 12, 8);

  // 파란 재킷
  ctx.fillStyle = "#2980b9";
  ctx.fillRect(px + 10, py + 22, 16, 11);

  // 파트너 포켓몬 따라다니기 효과 (두 번째 사진의 포켓몬 연출)
  ctx.fillStyle = "#f39c12"; // 피카츄/포켓몬 주황 노랑
  ctx.beginPath();
  ctx.arc(px + 6, py + 28, 5, 0, Math.PI * 2);
  ctx.fill();
}}

function render() {{
  resizeCanvas();
  const grid = galarMaps[currentMap];

  for (let r = 0; r < grid.length; r++) {{
    for (let c = 0; c < grid[0].length; c++) {{
      drawTile(grid[r][c], c, r);
    }}
  }}
  drawPlayer();
}}

// 이동 및 상호작용 로직
function movePlayer(dx, dy) {{
  const grid = galarMaps[currentMap];
  let newX = player.x + dx;
  let newY = player.y + dy;

  // 맵 경계 확인
  if (newY >= 0 && newY < grid.length && newX >= 0 && newX < grid[0].length) {{
    let tile = grid[newY][newX];

    if (tile !== 1) {{ // 장애물(1)이 아니면 이동
      player.x = newX;
      player.y = newY;

      // 🚪 워프 타일(2) 이동 로직
      if (tile === 2) {{
        let warpKey = `${{currentMap}},${{newX}},${{newY}}`;
        if (warpDestinations[warpKey]) {{
          let dest = warpDestinations[warpKey];
          currentMap = dest.map;
          player.x = dest.x;
          player.y = dest.y;
          dialogueText.innerText = `🔮 ${{currentMap}} (으)로 이동했습니다!`;
        }} else {{
          dialogueText.innerText = `현재 위치: ${{currentMap}}`;
        }}
      }}
      // 🌾 풀숲 타일(3) 인카운터 로직
      else if (tile === 3) {{
        dialogueText.innerText = "🌿 풀숲에서 야생 포켓몬이 나타났다!";
      }} 
      else {{
        dialogueText.innerText = `현재 위치: ${{currentMap}} (${{player.x}}, ${{player.y}})`;
      }}
    }} else {{
      dialogueText.innerText = "🧱 막힌 길입니다.";
    }}
  }}
  render();
}}

// 키보드 조작 수신
window.addEventListener('keydown', function(e) {{
  let key = e.key.toLowerCase();

  if (key === 'arrowup' || key === 'w') {{ player.facing = 'up'; movePlayer(0, -1); }}
  else if (key === 'arrowdown' || key === 's') {{ player.facing = 'down'; movePlayer(0, 1); }}
  else if (key === 'arrowleft' || key === 'a') {{ player.facing = 'left'; movePlayer(-1, 0); }}
  else if (key === 'arrowright' || key === 'd') {{ player.facing = 'right'; movePlayer(1, 0); }}
  else if (key === 'z') {{
    // Z키: 앞 칸 조사하기
    dialogueText.innerText = `[${{currentMap}}] 주변을 둘러보았다. 정적이 흐르고 있다.`;
  }}
}});

// 최초 렌더링
render();
</script>

</body>
</html>
"""

# Streamlit 앱 실행 화면에 캔버스 엔진 삽입
components.html(pokemon_canvas_app, height=520)
import base64
import json
from io import BytesIO
import PIL.Image
import streamlit as st
import streamlit.components.v1 as components

st.set_page_config(
    page_title="Galar Region - World Map Game", layout="wide"
)

# 1. 가라르 지방 거점 지역 위치 데이터
LOCATIONS = {
    "Postwick": {"x": 200, "y": 880, "desc": "조용한 시골 마을 펄롱마을입니다."},
    "Route 1": {"x": 710, "y": 880, "desc": "1번 도로입니다."},
    "Route 2": {"x": 500, "y": 880, "desc": "2번 도로입니다. 호수가 보입니다."},
    "Motostoke": {"x": 500, "y": 660, "desc": "증기기관의 도시 엔진시티입니다."},
    "Route 3": {"x": 310, "y": 670, "desc": "3번 도로입니다."},
    "Turffield": {"x": 190, "y": 640, "desc": "지상화가 그려진 터프마을입니다."},
    "Route 6": {"x": 250, "y": 440, "desc": "6번 도로입니다. 황야로 이어집니다."},
    "Stow-on-Side": {
        "x": 100,
        "y": 380,
        "desc": "유적이 서려있는 레터마을입니다.",
    },
    "Ballonlea": {
        "x": 210,
        "y": 150,
        "desc": "버섯과 빛이 가득한 아라베스크마을입니다.",
    },
    "Hammerlocke": {
        "x": 480,
        "y": 420,
        "desc": "성벽으로 둘러싸인 너클시티입니다.",
    },
    "Route 7": {"x": 480, "y": 280, "desc": "7번 도로입니다."},
    "Route 8": {"x": 620, "y": 280, "desc": "설원으로 연결되는 8번 도로입니다."},
    "Circhester": {
        "x": 730,
        "y": 280,
        "desc": "눈으로 덮인 키르쿠스마을입니다.",
    },
    "Route 9": {"x": 830, "y": 280, "desc": "해안가로 이어지는 9번 도로입니다."},
    "Spikemuth": {
        "x": 930,
        "y": 230,
        "desc": "네온사인이 빛나는 스파이크마을입니다.",
    },
    "Hulbury": {
        "x": 840,
        "y": 600,
        "desc": "바다가 보이는 항구도시 바우마을입니다.",
    },
    "Wyndon": {
        "x": 480,
        "y": 100,
        "desc": "포켓몬 리그가 열리는 슛시티입니다.",
    },
}

locations_json = json.dumps(LOCATIONS)

# 2. 이미지 업로드 처리
st.title("🗺️ 가라르 지방 전체 맵 탐험")
uploaded_file = st.file_uploader(
    "가라르 지방 맵 이미지를 업로드하세요 (JPG/PNG)", type=["png", "jpg", "jpeg"]
)

img_base64 = ""
if uploaded_file is not None:
    img = PIL.Image.open(uploaded_file)
    buffered = BytesIO()
    img.save(buffered, format="PNG")
    img_base64 = base64.b64encode(buffered.getvalue()).decode()
else:
    st.info("💡 전체 맵 이미지 파일을 업로드하면 배경으로 적용됩니다.")

# 3. HTML5 Canvas 탐험 엔진 + 도트 캐릭터 렌더링
world_map_html = f"""
<!DOCTYPE html>
<html>
<head>
<style>
  body {{
    background-color: #121212;
    color: white;
    font-family: 'Malgun Gothic', sans-serif;
    display: flex;
    flex-direction: column;
    align-items: center;
    margin: 0;
    padding: 10px;
  }}
  #game-frame {{
    background: #222;
    border: 3px solid #444;
    border-radius: 10px;
    padding: 12px;
    box-shadow: 0 8px 20px rgba(0,0,0,0.8);
    display: flex;
    flex-direction: column;
    align-items: center;
  }}
  #canvas-wrapper {{
    position: relative;
    border: 2px solid #000;
    border-radius: 6px;
    overflow: hidden;
  }}
  canvas {{
    display: block;
    background: #111;
  }}
  #dialogue-box {{
    width: 100%;
    max-width: 960px;
    height: 70px;
    background: #fdfdfd;
    border: 4px solid #4a4a4a;
    outline: 2px solid #ffffff;
    border-radius: 8px;
    margin-top: 10px;
    padding: 10px 16px;
    box-sizing: border-box;
    display: flex;
    justify-content: space-between;
    align-items: center;
    color: #111;
    font-size: 16px;
    font-weight: bold;
  }}
  .controls-info {{
    margin-top: 8px;
    font-size: 13px;
    color: #aaa;
  }}
</style>
</head>
<body>

<div id="game-frame">
  <div id="canvas-wrapper">
    <canvas id="mapCanvas" width="960" height="540"></canvas>
  </div>

  <div id="dialogue-box">
    <span id="dialogue-text">Postwick (펄롱마을) 부근입니다. 방향키로 탐험하세요!</span>
    <span style="font-size:12px; color:#666;">[Z: 지역 정보]</span>
  </div>

  <div class="controls-info">
    🎮 이동: 방향키 (Arrow Keys) / WASD &nbsp;|&nbsp; 🔍 정보 확인: Z 키
  </div>
</div>

<script>
const canvas = document.getElementById("mapCanvas");
const ctx = canvas.getContext("2d");
const dialogueText = document.getElementById("dialogue-text");

const locations = {locations_json};
let imgB64 = "{img_base64}";

let mapImg = new Image();
if (imgB64) {{
  mapImg.src = "data:image/png;base64," + imgB64;
}}

let player = {{
  x: 200,
  y: 475,
  speed: 6
}};

// 업로드해주신 레드 캐릭터 도트 픽셀 그리드 (16x16 배열)
// 0:투명, 1:검은 외곽선, 2:빨강(모자/옷), 3:하양(모자마크), 4:살구색(얼굴/손), 5:파랑(바지/셔츠), 6:어두운빨강
const redSprite = [
  [0,0,0,0,1,1,1,1,1,1,0,0,0,0,0,0],
  [0,0,0,1,2,2,2,2,2,2,1,0,0,0,0,0],
  [0,0,1,2,2,2,2,2,2,2,2,1,0,0,0,0],
  [0,0,1,2,2,3,3,3,3,2,2,1,0,0,0,0],
  [0,1,1,3,3,3,3,3,3,3,3,1,1,0,0,0],
  [0,1,4,1,1,1,1,1,1,1,1,4,1,0,0,0],
  [0,1,4,4,1,4,4,4,4,1,4,4,1,0,0,0],
  [0,0,1,4,4,4,4,4,4,4,4,1,0,0,0,0],
  [0,0,0,1,1,1,1,1,1,1,1,0,0,0,0,0],
  [0,0,1,5,2,2,3,3,2,2,5,1,0,0,0,0],
  [0,1,4,5,2,2,2,2,2,2,5,4,1,0,0,0],
  [0,1,4,1,2,2,2,2,2,2,1,4,1,0,0,0],
  [0,0,1,1,5,5,1,1,5,5,1,1,0,0,0,0],
  [0,0,0,1,5,5,1,1,5,5,1,0,0,0,0,0],
  [0,0,0,1,5,5,1,1,5,5,1,0,0,0,0,0],
  [0,0,0,1,1,1,0,0,1,1,1,0,0,0,0,0]
];

const colorPalette = {{
  1: "#1b121c", // 검은색 외곽선
  2: "#e74c3c", // 빨간색 모자/옷
  3: "#ffffff", // 흰색 챙/마크
  4: "#ffdbac", // 피부 살구색
  5: "#2c3e50", // 바지/셔츠 파란색
}};

// 맵 크기에 맞춰 비율에 맞게 작은 사이즈(24x24 픽셀)로 캐릭터 그리기
function drawRedPlayer(px, py) {{
  const pixelSize = 1.5; // 16x16 도트를 24x24 크기로 축소/맞춤 렌더링
  const startX = px - (16 * pixelSize) / 2;
  const startY = py - (16 * pixelSize) / 2;

  for (let r = 0; r < 16; r++) {{
    for (let c = 0; c < 16; c++) {{
      let colorCode = redSprite[r][c];
      if (colorCode !== 0) {{
        ctx.fillStyle = colorPalette[colorCode];
        ctx.fillRect(
          startX + (c * pixelSize),
          startY + (r * pixelSize),
          pixelSize,
          pixelSize
        );
      }}
    }}
  }}
}}

function drawMap() {{
  ctx.clearRect(0, 0, canvas.width, canvas.height);

  // 1. 배경 이미지 그리기
  if (mapImg.complete && mapImg.naturalWidth !== 0) {{
    ctx.drawImage(mapImg, 0, 0, canvas.width, canvas.height);
  }} else {{
    ctx.fillStyle = "#2e5a27";
    ctx.fillRect(0, 0, canvas.width, canvas.height);
    ctx.fillStyle = "#ffffff";
    ctx.font = "16px sans-serif";
    ctx.fillText("상단에서 맵 이미지를 업로드하면 실제 가라르 지방 지도 위를 탐험할 수 있습니다.", 200, 270);
  }}

  // 2. 지역 거점 위치 핀 마커 표시
  for (let key in locations) {{
    let loc = locations[key];
    let mapX = (loc.x / 1000) * canvas.width;
    let mapY = (loc.y / 1000) * canvas.height;

    ctx.fillStyle = "rgba(255, 235, 59, 0.5)";
    ctx.beginPath();
    ctx.arc(mapX, mapY, 5, 0, Math.PI * 2);
    ctx.fill();
  }}

  // 3. 맵 비율에 맞춘 도트 레드 캐릭터 그리기
  drawRedPlayer(player.x, player.y);
}}

function checkCurrentLocation() {{
  let found = false;
  for (let key in locations) {{
    let loc = locations[key];
    let mapX = (loc.x / 1000) * canvas.width;
    let mapY = (loc.y / 1000) * canvas.height;

    let dist = Math.hypot(player.x - mapX, player.y - mapY);
    if (dist < 30) {{
      dialogueText.innerText = `📍 [${{key}}] ${{loc.desc}}`;
      found = true;
      break;
    }}
  }}
  if (!found) {{
    dialogueText.innerText = `현재 위치: (${{Math.round(player.x)}}, ${{Math.round(player.y)}}) - 가라르 지방을 여행 중...`;
  }}
}}

window.addEventListener('keydown', function(e) {{
  let key = e.key.toLowerCase();
  
  if (key === 'arrowup' || key === 'w') player.y = Math.max(10, player.y - player.speed);
  if (key === 'arrowdown' || key === 's') player.y = Math.min(canvas.height - 10, player.y + player.speed);
  if (key === 'arrowleft' || key === 'a') player.x = Math.max(10, player.x - player.speed);
  if (key === 'arrowright' || key === 'd') player.x = Math.min(canvas.width - 10, player.x + player.speed);

  checkCurrentLocation();
  drawMap();
}});

mapImg.onload = function() {{
  drawMap();
}};

drawMap();
</script>

</body>
</html>
"""

components.html(world_map_html, height=720)
