import os
import re
from dotenv import load_dotenv
import pytest
from playwright.sync_api import Page, expect

load_dotenv()


@pytest.fixture
def project_list_url() -> str:
    base_url = (os.getenv("BASE_URL") or "").strip().rstrip("/")
    if not base_url:
        raise ValueError("BASE_URL 환경변수가 설정되지 않았습니다.")
    return f"{base_url}/project-list"


def test_제목_검색(page: Page, project_list_url: str) -> None:
    page.goto(project_list_url)

    search_input = page.get_by_placeholder("제목을 입력해주세요.").first
    expect(search_input).to_be_visible()

    keyword = "쇼핑몰"
    # 실측 일자: 2026-12-13
    expected_count = 7

    search_input.fill(keyword)
    search_input.press("Enter")

    cards = page.get_by_test_id("project-list-item")
    expect(cards).to_have_count(expected_count)

    for idx in range(expected_count):
        card = cards.nth(idx)
        expect(card).to_be_visible()
        expect(card).to_contain_text(keyword)


def test_검색_결과_없음(page: Page, project_list_url: str) -> None:
    page.goto(project_list_url)

    search_input = page.get_by_placeholder("제목을 입력해주세요.").first
    expect(search_input).to_be_visible()

    search_input.fill("절대존재하지않을검색어_987654")
    search_input.press("Enter")

    cards = page.get_by_test_id("project-list-item")
    expect(cards).to_have_count(0)
    expect(page.get_by_text("찾으시는 프로젝트를 찾지 못했습니다.").first).to_be_visible()


def test_진행_중만_보기(page: Page, project_list_url: str) -> None:
    page.goto(project_list_url)

    active_switch = page.get_by_role("checkbox").first
    expect(active_switch).to_be_visible()

    active_switch.check()
    expect(active_switch).to_be_checked()
    expect(page).to_have_url(re.compile(r"isActvProjYn=Y"))
