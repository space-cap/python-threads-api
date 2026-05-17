# Python Threads API

Python으로 Meta Threads API를 호출해 텍스트 글과 이미지 글을 게시하는 예제 프로젝트입니다.
`uv`를 사용해 실행하며, 토큰과 사용자 ID 같은 민감한 값은 `.env` 파일에서 읽습니다.

## Features

- 텍스트 Threads 게시
- 이미지 URL 기반 Threads 게시
- 단기 토큰을 장기 토큰으로 교환
- 장기 토큰 유효기간 확인
- 장기 토큰 refresh

## Requirements

- Python 3.12+
- uv
- Meta Developer App
- Threads API 권한이 포함된 access token

## Setup

저장소를 받은 뒤 의존성을 설치합니다.

```powershell
uv sync
```

`.env.example`을 참고해 프로젝트 루트에 `.env` 파일을 만듭니다.

```env
THREADS_USER_ID=your_threads_user_id
ACCESS_TOKEN=your_threads_access_token
APP_SECRET=your_meta_app_secret
SHORT_LIVED_TOKEN=your_short_lived_explorer_token
```

`.env` 파일은 Git에 커밋하지 않습니다. 실제 토큰이 이미 코드나 커밋 이력에 들어갔다면 토큰을 재발급하는 것이 안전합니다.

## Environment Variables

| Name | Required | Used by | Description |
| --- | --- | --- | --- |
| `THREADS_USER_ID` | Yes | `main.py`, `post_image.py` | Threads 사용자 ID |
| `ACCESS_TOKEN` | Yes | `main.py`, `post_image.py`, `check_token_info.py`, `refresh_token.py` | Threads API access token |
| `APP_SECRET` | Yes | `get_long_lived_token.py` | Meta 앱 시크릿 |
| `SHORT_LIVED_TOKEN` | Yes | `get_long_lived_token.py` | Graph API Explorer 등에서 발급받은 단기 토큰 |

## Usage

### 1. Check Token Info

현재 `.env`의 `ACCESS_TOKEN`이 유효한지 확인합니다.

```powershell
uv run check_token_info.py
```

### 2. Exchange Short-Lived Token

단기 토큰을 장기 토큰으로 교환합니다.

```powershell
uv run get_long_lived_token.py
```

성공하면 출력된 장기 토큰을 `.env`의 `ACCESS_TOKEN` 값으로 업데이트합니다.

### 3. Post Text

기본 문구로 텍스트 글을 게시합니다.

```powershell
uv run main.py
```

원하는 문구를 직접 넘길 수도 있습니다.

```powershell
uv run main.py "오늘의 Threads API 테스트입니다."
```

### 4. Post Image

이미지 글을 게시합니다. 이미지 파일 경로가 아니라 Threads 서버가 접근할 수 있는 공개 이미지 URL이 필요합니다.

```powershell
uv run post_image.py "https://example.com/image.jpg"
```

본문과 대체 텍스트를 함께 지정할 수도 있습니다.

```powershell
uv run post_image.py "https://example.com/image.jpg" "이미지와 함께 올리는 글" --alt-text "이미지 설명"
```

### 5. Refresh Long-Lived Token

장기 토큰을 refresh합니다.

```powershell
uv run refresh_token.py
```

성공하면 출력된 새 토큰을 `.env`의 `ACCESS_TOKEN` 값으로 업데이트합니다.

## Project Structure

```text
.
├── main.py                  # 텍스트 Threads 게시
├── post_image.py            # 이미지 Threads 게시
├── check_token_info.py      # 토큰 유효성 및 만료일 확인
├── get_long_lived_token.py  # 단기 토큰을 장기 토큰으로 교환
├── refresh_token.py         # 장기 토큰 refresh
├── .env.example             # 환경변수 예시
├── pyproject.toml           # 프로젝트 및 ruff 설정
└── docs/
    └── privacy.html         # Meta 앱용 개인정보 처리방침 예시
```

## Notes

- Threads 게시 API는 컨테이너 생성 후 publish하는 2단계 흐름으로 동작합니다.
- 이미지 게시에는 공개적으로 접근 가능한 이미지 URL이 필요합니다.
- 장기 토큰 refresh는 발급 후 일정 기간이 지나야 가능할 수 있습니다.
- `pyproject.toml`의 `ruff` 줄 길이는 88자로 설정되어 있습니다.
