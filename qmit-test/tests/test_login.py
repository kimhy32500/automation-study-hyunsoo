import os
from dotenv import load_dotenv
import pytest
from playwright.sync_api import Page, expect

load_dotenv()

ERROR_MSG = "비밀번호가 올바르지 않습니다. 다시 한번 확인해주세요."

@pytest.fixture
def qmit_base_url() -> str:
    url = (os.getenv("BASE_URL") or "").strip().rstrip("/")
    if not url:
        raise ValueError("BASE_URL 환경변수가 설정되지 않았습니다.")
    return url


@pytest.fixture
def credentials() -> tuple[str, str]:
    user_id = (os.getenv("QMIT_ID") or "").strip()
    user_pw = (os.getenv("QMIT_PW") or "").strip()
    if not user_id or not user_pw:
        raise ValueError("QMIT_ID 또는 QMIT_PW 환경변수가 설정되지 않았습니다.")
    return user_id, user_pw


def 로그인(page: Page, login_url: str, email: str, password: str) -> None:
    """로그인 화면 로딩을 확인한 뒤 이메일·비밀번호 입력 및 로그인 버튼을 클릭한다."""
    page.goto(login_url)
    email_input = page.get_by_placeholder("이메일을 입력해주세요.").first
    password_input = page.get_by_placeholder("비밀번호를 입력해주세요.").first
    submit_btn = page.get_by_role("button", name="로그인 하기").first

    expect(email_input).to_be_visible()
    email_input.fill(email)
    password_input.fill(password)
    submit_btn.click()


def test_로그인_성공(page: Page, qmit_base_url: str, credentials: tuple[str, str]) -> None:
    qmit_id, qmit_pw = credentials
    로그인(page, f"{qmit_base_url}/login", qmit_id, qmit_pw)

    # 실험
    # assert page.url == f"{qmit_base_url}/"
    expect(page).to_have_url(f"{qmit_base_url}/")
    expect(page.get_by_role("button", name="마이페이지").first).to_be_visible()


def test_틀린_비밀번호(page: Page, qmit_base_url: str, credentials: tuple[str, str]) -> None:
    qmit_id, _ = credentials
    로그인(page, f"{qmit_base_url}/login", qmit_id, "WrongPassword123!@#")

    error_box = page.get_by_text(ERROR_MSG).first
    expect(error_box).to_be_visible()
    expect(error_box).to_have_text(ERROR_MSG)
    expect(page).to_have_url(f"{qmit_base_url}/login")


def test_가입하지_않은_이메일(page: Page, qmit_base_url: str) -> None:
    로그인(page, f"{qmit_base_url}/login", "unregistered_qmit_user_9999@example.com", "AnyPassword123!@#")

    error_box = page.get_by_text(ERROR_MSG).first
    expect(error_box).to_be_visible()
    expect(error_box).to_have_text(ERROR_MSG)


def test_이메일_형식_오류(page: Page, qmit_base_url: str) -> None:
    page.goto(f"{qmit_base_url}/login")

    email_input = page.get_by_placeholder("이메일을 입력해주세요.").first
    password_input = page.get_by_placeholder("비밀번호를 입력해주세요.").first
    submit_btn = page.get_by_role("button", name="로그인 하기").first
    format_guide = page.get_by_text("이메일이 올바르지 않습니다.").first

    expect(email_input).to_be_visible()
    expect(format_guide).to_be_hidden()

    email_input.fill("invalid-email-format")
    password_input.fill("AnyPassword123!@#")
    submit_btn.click()

    expect(format_guide).to_be_visible()


def test_로그인_버튼_활성화(page: Page, qmit_base_url: str, credentials: tuple[str, str]) -> None:
    qmit_id, qmit_pw = credentials
    page.goto(f"{qmit_base_url}/login")

    email_input = page.get_by_placeholder("이메일을 입력해주세요.").first
    password_input = page.get_by_placeholder("비밀번호를 입력해주세요.").first
    submit_btn = page.get_by_role("button", name="로그인 하기").first

    expect(email_input).to_be_visible()
    expect(submit_btn).to_be_disabled()

    email_input.fill(qmit_id)
    expect(submit_btn).to_be_disabled()

    password_input.fill(qmit_pw)
    expect(submit_btn).to_be_enabled()


def test_로그아웃(page: Page, qmit_base_url: str, credentials: tuple[str, str]) -> None:
    qmit_id, qmit_pw = credentials
    로그인(page, f"{qmit_base_url}/login", qmit_id, qmit_pw)
    expect(page).to_have_url(f"{qmit_base_url}/")

    mypage_btn = page.get_by_role("button", name="마이페이지").first
    expect(mypage_btn).to_be_visible()
    mypage_btn.click()

    logout_btn = page.get_by_role("button", name="로그아웃").first
    expect(logout_btn).to_be_visible()
    logout_btn.click()

    expect(page.get_by_role("button", name="로그인", exact=True).first).to_be_visible()
