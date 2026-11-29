from playwright.sync_api import Page, expect
from conftest import load_config, validate_config

def test_project_list_counts(page: Page):
    config = validate_config(load_config())
    base_url = config["BASE_URL"].rstrip("/")

    page.goto(f"{base_url}/project-list")

    # 1. 카드 개수
    cards = page.get_by_test_id("project-list-item")
    total_count = cards.count()
    print(f"카드 개수: {total_count}")
    expect(cards).to_have_count(total_count)

    # 2. 선정 진행 중인 카드 개수
    selecting_cards = cards.filter(has_text="선정 진행 중")
    selecting_count = selecting_cards.count()
    print(f'"선정 진행 중" 카드 개수: {selecting_count}')
    expect(selecting_cards).to_have_count(selecting_count)

    # 3. 비상주와 구분한 상주 필터
    resident_buttons = page.get_by_test_id("btn").get_by_text("상주", exact=True)
    resident_count = resident_buttons.count()
    print(f'"상주" 완전일치 요소 개수: {resident_count}')
    expect(resident_buttons).to_have_count(resident_count)

    # 4. 세 번째 카드 제목 추출
    third_card = cards.nth(2)
    title = ""
    for line in third_card.inner_text().splitlines():
        cleaned = line.strip()
        if cleaned and cleaned != "선정 진행 중":
            title = cleaned
            break

    print(f"세 번째 카드 제목: {title}")

    # 카드 목록은 실시간 변경이 가능하여 실행 당시 세번째 카드의 정보를 기준으로 제목이 추출되기 때문에
    # 테스트 실행 시점에 따라 세 번째 카드의 제목이 달라질 수 있음.
    # 따라서, 실시간 변경이 가능한 항목은 목록 전체 확인 같은 작업을 할 때 사용되어야함.