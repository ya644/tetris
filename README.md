# Neon Blocks

SPA 테트리스 게임입니다. Python 3.12, FastAPI, Uvicorn을 사용합니다.

## 실행

```sh
cd /home/kimyo/prj/tetris
uv sync
uv run uvicorn app:app --host 127.0.0.1 --port 8000
```

브라우저에서 http://127.0.0.1:8000 을 여세요.

## 조작

←/→ 또는 A/D: 이동 · ↑ 또는 W: 회전 · ↓ 또는 S: 소프트 드롭 · Space: 하드 드롭 · C/Shift: 홀드 · P/Esc: 일시정지

화면 하단 터치 버튼도 지원합니다. 점수/최고 기록, 라인/레벨, 미리보기, 재시작 및 라인 클리어 점수를 포함합니다. 선택 API는 `GET /api/scores`, `POST /api/scores` (`name`, `score`, `lines`)입니다. 점수 저장소는 서버 메모리 기반으로 재시작 시 초기화됩니다.

## 검사

```sh
uv run pytest -q
node --check static/game.js
```
