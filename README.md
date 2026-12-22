# yeongjinjoo · 데이터 분석과 AI 서비스 기획

반복해서 확인하는 일을 자동화하고, 결과를 다시 검증하는 방법을 설계합니다. 경영정보와 통계를 공부하며 데이터 분석, 서비스 기획, 소프트웨어 QA를 개인 프로젝트로 연결해 왔습니다.

![검증 사례 세 가지. 주거화재 52,830건의 지역별 집계, 모의 주문 보고서의 1원 차이, 은행 고객 반응 분류에서 놓친 75건](portfolio.svg)

## 먼저 보실 프로젝트

| 프로젝트 | 해결하려던 문제와 확인 방법 | 직접 보기 |
|---|---|---|
| [KoreaStock × Alpha Desk](https://github.com/yeongjinjoo/koreastock) | 같은 매수 후보라도 투자 한도와 손절 이력에 따라 승인이 달라집니다. 별도 감사 프로그램이 기록과 보고 금액을 대조합니다. | [모의 주문 실험](https://yeongjinjoo.github.io/koreastock/) |
| [Data Analysis Studio](https://github.com/yeongjinjoo/data-analysis-studio) | 전국 화재 기록에서 주거화재를 분리하고 229개 시군구의 점검 우선순위를 비교했습니다. 검수 중 피해액 단위와 시설 분류를 정정했습니다. | [지역별 비교](https://yeongjinjoo.github.io/data-analysis-studio/) |
| [My Radar](https://github.com/yeongjinjoo/my-radar-public) | 채용공고·논문·공시를 매번 다시 찾는 수고를 줄이기 위해 요청 조건을 저장하고 변화와 원문 근거를 전달합니다. | [검색 품질 테스트](https://github.com/yeongjinjoo/my-radar-public/blob/main/tests/relevance.test.mjs) |
| [AI Learning Blog](https://github.com/yeongjinjoo/ai-learning-blog) | 비전공자용 AI 수업 11편에 도해와 퀴즈를 넣었습니다. 검토 에이전트와 검색어 가설을 비교해 제목 수정 방향을 정했습니다. | [수업 읽기](https://yeongjinjoo.github.io/ai-learning-blog/) |
| [Company Agent](https://github.com/yeongjinjoo/company-agent) | 기업마다 다른 문서 양식을 다룰 때 자료 분석, 초안 작성, 검수 담당자가 어떤 정보를 주고받을지 설계했습니다. | [검토 규칙](https://github.com/yeongjinjoo/company-agent/blob/main/workflow.md) |
| [자리봄](https://github.com/yeongjinjoo/jaribom) | 매진 열차의 빈자리 알림에서 늦게 도착한 응답과 중복 안내를 줄였습니다. 모의 좌석으로 동작을 확인할 수 있습니다. | [알림 체험](https://yeongjinjoo.github.io/jaribom/) |

## 결과를 다시 확인하는 방법

**목표와 기준 설정 → 구현·분석 → 별도 검토 → 수정 후 재검사 → 직접 최종 판단**

- **코드로 다시 계산합니다.** [KS Manager](https://github.com/yeongjinjoo/koreastock/blob/main/ks_manager.py)는 매매 코드를 불러오지 않고 원본 기록을 읽기 전용으로 조회합니다. [모의 테스트](https://github.com/yeongjinjoo/koreastock/blob/main/tests/test_flow.py)에서 보고서에 1원 오차를 넣어 탐지 여부를 확인합니다.
- **서로 다른 관점으로 검토합니다.** [Blog Manager](https://github.com/yeongjinjoo/ai-learning-blog/tree/main/blog_manager)에서는 주제 조사, 글 진단, 성과 분석을 세 역할로 나눴습니다. 비교형 검색어가 세 쌍 중 한 쌍에서만 앞서 제목 일괄 변경을 보류했습니다.
- **분석 결과를 화면까지 대조합니다.** [집계 검증 코드](https://github.com/yeongjinjoo/data-analysis-studio/blob/main/validate.py)는 지역별 점수를 재계산한 뒤 웹 데모의 표시 값과 건수를 확인합니다.

## 분야별 프로젝트 더 보기

| 분야 | 프로젝트 | 핵심 질문 |
|---|---|---|
| 머신러닝 · CRM | [R 분석 4건](https://github.com/yeongjinjoo/machine-learning-portfolio) | 정확도 90.8%인 모델이 실제 반응 고객 114명 중 75명을 왜 놓쳤을까? |
| 콘텐츠 자동화 | [This Week in AI](https://github.com/yeongjinjoo/ai-trend-archive) · [뉴스레터 74편](https://yeongjinjoo.github.io/ai-trend-archive/) | 같은 조사 결과를 네 언어의 뉴스레터와 카드뉴스로 어떻게 구성할까? |
| 접근성 · AI 서비스 | [애니원 톡](https://github.com/yeongjinjoo/upstage-kiosk) | 고령층이 메뉴 사진을 한 번만 입력하고 가격을 이어서 물어볼 수 있을까? |
| 개인화 서비스 | [오늘쓸모](https://github.com/yeongjinjoo/today-sense-public) | 생활 유형과 난이도에 꼭 맞는 콘텐츠가 없으면 무엇을 보여 줄까? |

## 사용 도구와 공개 범위

- **데이터 분석**　Python · R · SQL · pandas · scikit-learn
- **서비스 개발**　FastAPI · React · JavaScript · Node.js · SQLite
- **설계와 검증**　Claude Code · Codex · pytest · Node.js Test Runner

문제 정의와 검토 기준, 최종 판단은 직접 맡고 구현과 검토 과정에서 AI를 활용했습니다. 각 저장소에 기존 프로젝트와 공개용 예제의 범위를 구분해 적었습니다. 실제 거래·개인별 정보·기업 내부 자료를 다루는 기능은 가상 입력과 집계 결과로 재구성했습니다.
