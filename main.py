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
