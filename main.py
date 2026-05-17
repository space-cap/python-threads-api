import argparse
import os
import time

import requests
from dotenv import load_dotenv


load_dotenv()

# DEFAULT_TEXT_TO_POST = "오늘 날씨 너무 덥다... 그래도 첫 포스트 작성 성공! #jay"
# 스레드에 올릴 코엑스 소개 본문 (줄바꿈 포함)
DEFAULT_TEXT_TO_POST = """📍 서울의 중심, 삼성동 코엑스(COEX)를 소개합니다!

비가 오나 눈이 오나 언제 가도 즐거운 복합 문화 공간 스타필드 코엑스몰 대정리 ✨

📚 별마당 도서관
코엑스의 시그니처! 거대한 책장 아래에서 책 한 권의 여유와 낭만을 즐길 수 있는 열린 문화 공간입니다. 사진 찍기에도 최고죠.

전시회부터 맛집, 쇼핑, 영화(메가박스), 아쿠아리움까지 하루 종일 돌아다녀도 시간이 모자란 곳! 주말 나들이나 실내 데이트 장소 고민 중이시라면 코엑스로 떠나보세요 🚀

#코엑스 #COEX #삼성동 #서울여행 #스타필드코엑스 #별마당도서관 #실내데이트 #주말나들이"""


def require_env(name: str) -> str:
    value = os.getenv(name)
    if not value:
        raise RuntimeError(
            f"Environment variable '{name}' is required. "
            "Set it before running this script."
        )
    return value


def parse_args() -> argparse.Namespace:
    parser = argparse.ArgumentParser(
        description="Post a text thread using the Threads API."
    )
    parser.add_argument(
        "text",
        nargs="?",
        default=DEFAULT_TEXT_TO_POST,
        help="The text content to publish to Threads.",
    )
    return parser.parse_args()


# ==========================================
# 1. 사용자 환경 변수 세팅
# ==========================================
THREADS_USER_ID = require_env("THREADS_USER_ID")
ACCESS_TOKEN = require_env("ACCESS_TOKEN")
TEXT_TO_POST = parse_args().text

# ==========================================
# 2. [1단계] 미디어 컨테이너 생성 (TEXT 타입)
# ==========================================
print("[1/2] 스레드 미디어 컨테이너 생성 요청 중...")
container_url = f"https://graph.threads.net/v1.0/{THREADS_USER_ID}/threads"
container_payload = {
    "media_type": "TEXT",
    "text": TEXT_TO_POST,
    "access_token": ACCESS_TOKEN
}

response_container = requests.post(container_url, data=container_payload)
container_data = response_container.json()

if "id" in container_data:
    container_id = container_data["id"]
    print(f"[OK] 1단계 성공! 생성된 컨테이너 ID: {container_id}")
    
    time.sleep(2) # 안정성을 위한 대기
    
    # ==========================================
    # 3. [2단계] 생성된 컨테이너 최종 게시(Publish)
    # ==========================================
    print("[2/2] 스레드 피드에 최종 게시 요청 중...")
    publish_url = f"https://graph.threads.net/v1.0/{THREADS_USER_ID}/threads_publish"
    publish_payload = {
        "creation_id": container_id,
        "access_token": ACCESS_TOKEN
    }
    
    response_publish = requests.post(publish_url, data=publish_payload)
    publish_data = response_publish.json()
    
    if "id" in publish_data:
        print(f"[OK] 스레드 포스팅 최종 성공! 포스트 ID: {publish_data['id']}")
    else:
        print("[ERROR] 2단계 게시 실패 원인:", publish_data)
else:
    print("[ERROR] 1단계 컨테이너 생성 실패 원인:", container_data)
