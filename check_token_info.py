import os
from datetime import datetime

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
# 1. 내 정보 세팅
# ==========================================
INPUT_TOKEN = require_env("ACCESS_TOKEN")
APP_ID = require_env("APP_ID")
APP_SECRET = require_env("APP_SECRET")

# ==========================================
# 2. 토큰 정보 조회 (Debug 엔드포인트)
# ==========================================
print("[RUN] 토큰 만료 시간 및 정보 조회 중...")

# Meta 그래프 API의 debug_token 엔드포인트를 사용합니다.
url = "https://graph.facebook.com/debug_token"
params = {
    "input_token": INPUT_TOKEN,
    "access_token": f"{APP_ID}|{APP_SECRET}"  # 앱ID와 시크릿을 파이프(|)로 묶어서 인증용으로 보냅니다.
}

response = requests.get(url, params=params)
res_data = response.json()

# ==========================================
# 3. 결과 파싱 및 출력
# ==========================================
if "data" in res_data:
    info = res_data["data"]
    
    is_valid = info.get("is_valid", False)
    expires_at_timestamp = info.get("data_access_expires_at", info.get("expires_at", 0))
    scopes = info.get("scopes", [])
    user_id = info.get("user_id", "Unknown")
    
    print("\n==========================================")
    print("[INFO] 토큰 검증 결과")
    print("==========================================")
    print(f"[OK] 토큰 유효 여부: {is_valid}")
    print(f"[INFO] 연결된 유저 ID: {user_id}")
    
    if expires_at_timestamp > 0:
        # 타임스탬프를 읽기 쉬운 날짜 포맷으로 변환
        expire_date = datetime.fromtimestamp(expires_at_timestamp).strftime('%Y-%m-%d %H:%M:%S')
        
        # 남은 시간 계산 (초 단위 -> 일 단위)
        now_timestamp = datetime.now().timestamp()
        remaining_seconds = expires_at_timestamp - now_timestamp
        remaining_days = int(remaining_seconds // 86400)
        
        print(f"[INFO] 만료 일시: {expire_date}")
        print(f"[INFO] 남은 기간: 약 {remaining_days}일 (정확히 {int(remaining_seconds)}초 남음)")
    else:
        print("[INFO] 만료 일시: 만료되지 않는 토큰이거나 시스템 무기한 토큰입니다.")
        
    print(f"[INFO] 포함된 권한(Scopes): {', '.join(scopes)}")
    print("==========================================")

else:
    print("[ERROR] 토큰 정보 조회 실패 원인:", res_data)
