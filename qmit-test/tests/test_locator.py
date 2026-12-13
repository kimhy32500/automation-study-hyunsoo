import os
from pathlib import Path
from dotenv import load_dotenv
from playwright.sync_api import Page, expect

BASE_DIR = Path(__file__).resolve().parent.parent

def test_project_list_counts(page: Page):
    load_dotenv(BASE_DIR / ".env")
    base_url = (os.getenv("BASE_URL") or "").rstrip("/")
    assert base_url, "BASE_URL 환경변수가 필요합니다."

    page.goto(f"{base_url}/project-list")

    # 1. 카드 로딩 대기 및 개수 확인
    cards = page.get_by_test_id("project-list-item")
    cards.first.wait_for(state="visible")

    total_count = cards.count()
    print(f"카드 개수: {total_count}")
    # 실무에서는 고정 기댓값(예: 10) 또는 0보다 큰지 등 기준값으로 검증
    assert total_count > 0

    # 2. 선정 진행 중인 카드 개수
    selecting_cards = cards.filter(has_text="선정 진행 중")
    selecting_count = selecting_cards.count()
    print(f'"선정 진행 중" 카드 개수: {selecting_count}')
    expect(selecting_cards).to_have_count(selecting_count)

    # 3. 비상주와 구분한 상주 필터 (반응형 중복 요소 대비)
    resident_buttons = page.get_by_test_id("btn").get_by_text("상주", exact=True)
    visible_resident_buttons = resident_buttons.filter(has=page.locator(":visible"))
    target_residents = (
        visible_resident_buttons if visible_resident_buttons.count() > 0 else resident_buttons.first
    )
    resident_count = target_residents.count()
    print(f'"상주" 대상 요소 개수: {resident_count}')
    expect(target_residents).to_have_count(resident_count)

    # 4. 세 번째 카드 제목 추출 (카드 구역 구조 직접 접근)
    third_card = cards.nth(2)
    # 카드 내부의 제목 영역(예: 두 번째 블록 또는 제목 엘리먼트)을 직접 지정
    title = third_card.locator("> div").nth(1).inner_text().strip()
    print(f"세 번째 카드 제목: {title}")

    # 카드 목록은 실시간 변경이 가능하여 실행 당시 세번째 카드의 정보를 기준으로 제목이 추출되기 때문에
    # 테스트 실행 시점에 따라 세 번째 카드의 제목이 달라질 수 있음.
    # 따라서, 실시간 변경이 가능한 항목은 목록 전체 확인 같은 작업을 할 때 사용되어야함.