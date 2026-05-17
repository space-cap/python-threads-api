import argparse
import os
import time

import requests
from dotenv import load_dotenv


load_dotenv()

DEFAULT_TEXT_TO_POST = "오늘 날씨 너무 덥다... 그래도 첫 포스트 작성 성공! #jay"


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
