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


CURRENT_LONG_LIVED_TOKEN = require_env("ACCESS_TOKEN")

print("[RUN] 장기 토큰 유효기간 연장(Refresh) 요청 중...")

url = "https://graph.threads.net/refresh_access_token"
params = {
    "grant_type": "th_refresh_token",
    "access_token": CURRENT_LONG_LIVED_TOKEN
}

response = requests.get(url, params=params)
data = response.json()

if "access_token" in data:
    new_token = data["access_token"]
    expires_in = data["expires_in"]
    
    print("\n[OK] 장기 토큰 연장 성공!")
    print(f"[TOKEN] 갱신된 장기 토큰 (오늘부터 다시 60일 유효):\n{new_token}\n")
    print(f"[INFO] 남은 유효 시간: {expires_in}초 (약 {expires_in // 86400}일)")
    print("[NEXT] 이 새 토큰으로 .env의 ACCESS_TOKEN 값을 업데이트해서 사용하세요.")
else:
    print("\n[ERROR] 장기 토큰 연장 실패!")
    print("[INFO] 장기 토큰은 발급받은 지 최소 30일이 지나야만 연장이 가능합니다.")
    print("[INFO] 원인 데이터:", data)
