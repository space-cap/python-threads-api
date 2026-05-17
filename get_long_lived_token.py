import os

import requests
from dotenv import load_dotenv


load_dotenv()


def require_env(name: str) -> str:
    value = os.getenv(name)
    if not value:
        raise RuntimeError(
            f"Environment variable '{name}' is required. "
            "Set it in .env before running this script."
        )
    return value


# ==========================================
# 1. 내 앱 및 토큰 정보 설정
# ==========================================
# APP_ID는 현재 API 호출에는 쓰지 않지만, 필요 시 .env에 함께 보관할 수 있습니다.
APP_SECRET = require_env("APP_SECRET")
SHORT_LIVED_TOKEN = require_env("SHORT_LIVED_TOKEN")

# ==========================================
# 2. 장기 토큰 교환 API 호출
# ==========================================
print("[RUN] 60일 장기 토큰으로 교환 요청 중...")

url = "https://graph.threads.net/access_token"
params = {
    "grant_type": "th_exchange_token",
    "client_secret": APP_SECRET,
    "access_token": SHORT_LIVED_TOKEN
}

response = requests.get(url, params=params)
data = response.json()

if "access_token" in data:
    long_lived_token = data["access_token"]
    token_type = data.get("token_type", "bearer")
    expires_in = data.get("expires_in", 0)
    
    print("\n[OK] 장기 토큰 발급 성공!")
    print(f"[TOKEN] 장기 토큰 (60일 유효):\n{long_lived_token}\n")
    print(f"[INFO] 남은 유효 시간: {expires_in}초 (약 {expires_in // 86400}일)")
    print("[NEXT] 이 장기 토큰을 .env의 ACCESS_TOKEN 값으로 바꾸면 됩니다.")
else:
    print("[ERROR] 장기 토큰 교환 실패 원인:", data)
