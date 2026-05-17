import argparse
import os
import time

import requests
from dotenv import load_dotenv


load_dotenv()

DEFAULT_TEXT_TO_POST = "이미지와 함께 올리는 첫 번째 Threads 포스트입니다."
DEFAULT_ALT_TEXT = "Threads API로 업로드한 이미지"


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
        description="Post an image thread using the Threads API."
    )
    parser.add_argument(
        "image_url",
        help="A public image URL that Threads can fetch.",
    )
    parser.add_argument(
        "text",
        nargs="?",
        default=DEFAULT_TEXT_TO_POST,
        help="Optional text to include with the image post.",
    )
    parser.add_argument(
        "--alt-text",
        default=DEFAULT_ALT_TEXT,
        help="Accessibility text for the image.",
    )
    return parser.parse_args()


THREADS_USER_ID = require_env("THREADS_USER_ID")
ACCESS_TOKEN = require_env("ACCESS_TOKEN")

args = parse_args()

print("[1/2] 이미지 컨테이너 생성 요청 중...")
container_url = f"https://graph.threads.net/v1.0/{THREADS_USER_ID}/threads"
container_payload = {
    "media_type": "IMAGE",
    "image_url": args.image_url,
    "text": args.text,
    "alt_text": args.alt_text,
    "access_token": ACCESS_TOKEN,
}

response_container = requests.post(container_url, data=container_payload)
container_data = response_container.json()

if "id" in container_data:
    container_id = container_data["id"]
    print(f"[OK] 1단계 성공! 생성된 컨테이너 ID: {container_id}")

    time.sleep(2)

    print("[2/2] 이미지 스레드 최종 게시 요청 중...")
    publish_url = f"https://graph.threads.net/v1.0/{THREADS_USER_ID}/threads_publish"
    publish_payload = {
        "creation_id": container_id,
        "access_token": ACCESS_TOKEN,
    }

    response_publish = requests.post(publish_url, data=publish_payload)
    publish_data = response_publish.json()

    if "id" in publish_data:
        print(f"[OK] 이미지 스레드 포스팅 성공! 포스트 ID: {publish_data['id']}")
    else:
        print("[ERROR] 2단계 게시 실패 원인:", publish_data)
else:
    print("[ERROR] 1단계 컨테이너 생성 실패 원인:", container_data)
