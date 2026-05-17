import requests

# ==========================================
# 1. 내 앱 및 토큰 정보 설정
# ==========================================
# ⚠️ Meta 개발자 센터 상단에서 볼 수 있는 앱 고유 ID입니다.
APP_ID = "YOUR_META_APP_ID"  

# ⚠️ 개발자 센터 -> 앱 설정 -> 기본 설정 등에서 확인 가능한 '앱 시크릿 코드'입니다.
APP_SECRET = "YOUR_META_APP_SECRET"  

# ⚠️ 방금 전 그래프 API 탐색기에서 새로 뽑은 따끈따끈한 '단기 토큰'입니다.
SHORT_LIVED_TOKEN = "YOUR_SHORT_LIVED_EXPLORER_TOKEN"

# ==========================================
# 2. 장기 토큰 교환 API 호출
# ==========================================
print("🔄 60일 장기 토큰으로 교환 요청 중...")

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
    
    print("\n🎉 장기 토큰 발급 성공!")
    print(f"🔑 장기 토큰 (60일 유효):\n{long_lived_token}\n")
    print(f"⏱️ 남은 유효 시간: {expires_in}초 (약 {expires_in // 86400}일)")
    print("💡 이 장기 토큰을 복사해서 main.py의 ACCESS_TOKEN에 갈아 끼우세요!")
else:
    print("❌ 장기 토큰 교환 실패 원인:", data)