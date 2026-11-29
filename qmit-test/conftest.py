import os
from pathlib import Path
from dotenv import load_dotenv
import pytest

BASE_DIR = Path(__file__).resolve().parent


def load_config():
    load_dotenv(BASE_DIR / ".env")

    config = {
        "QMIT_ID": os.getenv("QMIT_ID"),
        "QMIT_PW": os.getenv("QMIT_PW"),
        "BASE_URL": os.getenv("BASE_URL"),
    }

    return config


def validate_config(config):
    miss_settings = []

    for key, value in config.items():
        if not value or not value.strip():
            miss_settings.append(key)

    if miss_settings:
        raise ValueError("필수 환경 설정 누락: " + ", ".join(miss_settings))

    return config


def print_config(config):
    print("환경설정 정보")
    print(f"로그인 ID: {config['QMIT_ID']}")

    login_pwd = config["QMIT_PW"]

    if login_pwd and len(login_pwd) > 1:
        masked_pwd = login_pwd[0] + "*" * (len(login_pwd) - 1)
    else:
        masked_pwd = "*"

    print(f"비밀번호: {masked_pwd}")
    print(f"기본 URL: {config['BASE_URL']}")


def main():
    try:
        config = load_config()
        validate_config(config)
        print_config(config)
    except ValueError as e:
        print(f"환경설정 오류 - {e}")


@pytest.fixture(scope="session", autouse=True)
def set_test_id_attribute(playwright):
    playwright.selectors.set_test_id_attribute("data-cy")


if __name__ == "__main__":
    main()