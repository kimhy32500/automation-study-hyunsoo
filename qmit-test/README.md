# Playwright 1주차 과제 - 돌아가는 테스트 프로젝트 만들기

## 1. 프로젝트 개요
- 작업 경로: `C:\Users\kimhy\Documents\automation-study-hyunsoo`
- 테스트 대상 사이트: `https://v369.dev.l-walk.com`
- 사용 기술 스택: Python, Pytest, Playwright (`pytest-playwright`)

---

## 2. 디렉토리 구조 및 파일 구성
- `qmit-test/test_main.py`: 테스트 스크립트
- `requirements.txt`: 프로젝트 의존성 고정 파일
- `README.md`: 과제 수행 결과 리포트

---

## 3. 의존성 관리
가상환경 내 패키지 버전 고정 명령어:
python -m pip freeze > requirements.txt

---

## 4. 테스트 시나리오
- 메인 페이지 타이틀 확인
- 성공 사례 버튼 노출 확인
- 버튼 클릭 동작 확인
- 성공 사례 화면 이동 확인
- 등록된 글 개수 확인
테스트 작성 완료.

---

## 5. 크로스 브라우저 테스트 결과
- Chromium 및 Firefox 환경에서 5개 테스트 항목 모두 통과 (PASS).(webkit 추가 확인 완료)
- ~~WebKit은 Windows 보안으로 실행 불가.~~ > npx playwright install webkit 설치 후 Pass 확인.
- 실행 명령어:
  python -m pytest -v
  python -m pytest -v --browser firefox
  python -m pytest -v --browser webkit

---

## 6. 테스트 실패 로그 실습
- 타이틀 검증 항목을 일부러 틀리게 수정하여 실행한 실패 로그:
  - Expected: `큐밋! SW 테스트 프로젝트 아웃소싱 플랫폼 - 틀린값`
  - Actual: `큐밋! SW 테스트 프로젝트 아웃소싱 플랫폼`
  - 로그: `AssertionError: Page title expected to be '큐밋! SW 테스트 프로젝트 아웃소싱 플랫폼 - 틀린값'`
- 실습 직후 코드는 정상 값으로 원복 완료.

---

## 7. URL 하드코딩 현황
- 하드코딩 개수: 1군데 (`URL = "https://v369.dev.l-walk.com"` 상단 변수 선언)
- 각 테스트 함수에서 해당 변수를 참조하여 사용 중

---

# Playwright 4주차 과제 — 로그인 시나리오와 검색 검증

## 1. 구현 파일
- `tests/test_login.py`: 로그인 성공/실패, 이메일 형식 오류, 로그인 버튼 활성화, 로그아웃 테스트 (6개)
- `tests/test_search.py`: 제목 검색, 검색 결과 없음, 진행 중만 보기 테스트 (3개)
- `README.md`: 4주차 실행 결과 정리

---

## 2. `test_로그인_성공` `assert page.url` 실패 로그 및 원인
`test_로그인_성공`의 주소 확인을 일시적으로 `assert page.url == ...`로 변경해 실행한 결과입니다(실습 후 `expect(page).to_have_url(...)`로 원복).

- 실패 로그:
_____________________________________________________ test_로그인_성공[chromium] _____________________________________________________

page = <Page url='https://v369.dev.l-walk.com/login'>, qmit_base_url = 'https://v369.dev.l-walk.com', credentials = ('***', '***')

    def test_로그인_성공(page: Page, qmit_base_url: str, credentials: tuple[str, str]) -> None:
        qmit_id, qmit_pw = credentials
        로그인(page, f"{qmit_base_url}/login", qmit_id, qmit_pw)

        # 실험
>       assert page.url == f"{qmit_base_url}/"
E       AssertionError: assert 'https://v369...alk.com/login' == 'https://v369.dev.l-walk.com/'
E         
E         - https://v369.dev.l-walk.com/
E         + https://v369.dev.l-walk.com/login
E         ?                             +++++

tests\test_login.py:46: AssertionError

- 원인: 로그인 클릭 직후 화면 전환(라우팅)이 끝나기 전에 assert로 한 번만 즉시 비교했기 때문에 /login 상태로 판정되어 실패했으며, expect(page).to_have_url(...)은 조건 충족 시까지 대기하므로 메인 이동 후 통과합니다.

---

## 3. pytest -v 2회 연속 실행 결과
(.venv) PS C:\Users\kimhy\Documents\automation-study-hyunsoo\qmit-test> python -m pytest tests/test_login.py tests/test_search.py -v
====================================================================================== test session starts ======================================================================================
platform win32 -- Python 3.15.2, pytest-9.2.0, pluggy-1.7.0 -- C:\Users\kimhy\Documents\automation-study-hyunsoo\qmit-test\.venv\Scripts\python.exe
cachedir: .pytest_cache
rootdir: C:\Users\kimhy\Documents\automation-study-hyunsoo\qmit-test
plugins: playwright-0.10.0
collected 9 items                                                                                                                                                                                

tests/test_login.py::test_로그인_성공[chromium] PASSED                                                                                                                                     [ 11%]
tests/test_login.py::test_틀린_비밀번호[chromium] PASSED                                                                                                                                   [ 22%]
tests/test_login.py::test_가입하지_않은_이메일[chromium] PASSED                                                                                                                            [ 33%]
tests/test_login.py::test_이메일_형식_오류[chromium] PASSED                                                                                                                                [ 44%]
tests/test_login.py::test_로그인_버튼_활성화[chromium] PASSED                                                                                                                              [ 55%]
tests/test_login.py::test_로그아웃[chromium] PASSED                                                                                                                                        [ 66%]
tests/test_search.py::test_제목_검색[chromium] PASSED                                                                                                                                      [ 77%]
tests/test_search.py::test_검색_결과_없음[chromium] PASSED                                                                                                                                 [ 88%]
tests/test_search.py::test_진행_중만_보기[chromium] PASSED                                                                                                                                 [100%]

======================================================================================= warnings summary ========================================================================================
tests/test_login.py::test_로그인_성공[chromium]
  C:\Users\kimhy\Documents\automation-study-hyunsoo\qmit-test\.venv\Lib\site-packages\_pytest\fixtures.py:1392: PytestRemovedIn10Warning: Session-scoped fixtures defined as instance methods are deprecated.
  Instance attributes set in the 'base_url' fixture will NOT be visible to test methods,
  as each test gets a new instance while the fixture runs only once per class.
  Use a @classmethod decorator below @pytest.fixture and set attributes on cls instead.
  See https://docs.pytest.org/en/stable/deprecations.html#class-scoped-fixture-as-instance-method
    fixturefunc = resolve_fixture_function(fixturedef, request)

.venv\Lib\site-packages\_pytest\cacheprovider.py:487
  C:\Users\kimhy\Documents\automation-study-hyunsoo\qmit-test\.venv\Lib\site-packages\_pytest\cacheprovider.py:487: PytestCacheWarning: could not create cache path C:\Users\kimhy\Documents\automation-study-hyunsoo\qmit-test\.pytest_cache\v\cache\nodeids: [WinError 183] 파일이 이미 있으므로 만들 수 없습니다: 'C:\\Users\\kimhy\\Documents\\automation-study-hyunsoo\\qmit-test\\.pytest_cache\\v\\cache'
    config.cache.set("cache/nodeids", sorted(str(n) for n in self.cached_nodeids))

-- Docs: https://docs.pytest.org/en/stable/how-to/capture-warnings.html
================================================================================ 9 passed, 2 warnings in 18.31s =================================================================================
(.venv) PS C:\Users\kimhy\Documents\automation-study-hyunsoo\qmit-test> python -m pytest tests/test_login.py tests/test_search.py -v
============================================================================== test session starts ===============================================================================
platform win32 -- Python 3.15.2, pytest-9.2.0, pluggy-1.7.0 -- C:\Users\kimhy\Documents\automation-study-hyunsoo\qmit-test\.venv\Scripts\python.exe
cachedir: .pytest_cache
rootdir: C:\Users\kimhy\Documents\automation-study-hyunsoo\qmit-test
plugins: playwright-0.10.0
collected 9 items                                                                                                                                                                 

tests/test_login.py::test_로그인_성공[chromium] PASSED                                                                                                                      [ 11%]
tests/test_login.py::test_틀린_비밀번호[chromium] PASSED                                                                                                                    [ 22%]
tests/test_login.py::test_가입하지_않은_이메일[chromium] PASSED                                                                                                             [ 33%]
tests/test_login.py::test_이메일_형식_오류[chromium] PASSED                                                                                                                 [ 44%]
tests/test_login.py::test_로그인_버튼_활성화[chromium] PASSED                                                                                                               [ 55%]
tests/test_login.py::test_로그아웃[chromium] PASSED                                                                                                                         [ 66%]
tests/test_search.py::test_제목_검색[chromium] PASSED                                                                                                                       [ 77%]
tests/test_search.py::test_검색_결과_없음[chromium] PASSED                                                                                                                  [ 88%]
tests/test_search.py::test_진행_중만_보기[chromium] PASSED                                                                                                                  [100%]

================================================================================ warnings summary ================================================================================
tests/test_login.py::test_로그인_성공[chromium]
  C:\Users\kimhy\Documents\automation-study-hyunsoo\qmit-test\.venv\Lib\site-packages\_pytest\fixtures.py:1392: PytestRemovedIn10Warning: Session-scoped fixtures defined as instance methods are deprecated.
  Instance attributes set in the 'base_url' fixture will NOT be visible to test methods,
  as each test gets a new instance while the fixture runs only once per class.
  Use a @classmethod decorator below @pytest.fixture and set attributes on cls instead.
  See https://docs.pytest.org/en/stable/deprecations.html#class-scoped-fixture-as-instance-method
    fixturefunc = resolve_fixture_function(fixturedef, request)

.venv\Lib\site-packages\_pytest\cacheprovider.py:487
  C:\Users\kimhy\Documents\automation-study-hyunsoo\qmit-test\.venv\Lib\site-packages\_pytest\cacheprovider.py:487: PytestCacheWarning: could not create cache path C:\Users\kimhy\Documents\automation-study-hyunsoo\qmit-test\.pytest_cache\v\cache\nodeids: [WinError 183] 파일이 이미 있으므로 만들 수 없습니다: 'C:\\Users\\kimhy\\Documents\\automation-study-hyunsoo\\qmit-test\\.pytest_cache\\v\\cache'
    config.cache.set("cache/nodeids", sorted(str(n) for n in self.cached_nodeids))

-- Docs: https://docs.pytest.org/en/stable/how-to/capture-warnings.html
========================================================================= 9 passed, 2 warnings in 20.92s =========================================================================
(.venv) PS C:\Users\kimhy\Documents\automation-study-hyunsoo\qmit-test> 