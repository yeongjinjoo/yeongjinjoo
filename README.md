# 데이터 분석 · AI 서비스 기획

경영정보와 통계를 공부하며 반복적인 확인 업무를 자동화해 왔습니다. 특히 시스템이 놓친 오류를 별도 프로그램이나 검토 에이전트로 찾는 과정에 관심이 있습니다.

![검증 사례 세 가지. 주거화재 52,830건의 지역별 집계, 모의 주문 보고서의 1원 차이, 은행 고객 반응 분류에서 놓친 75건](portfolio.svg)

## 대표 프로젝트

| 프로젝트 | 설계와 검증 |
|---|---|
| [KoreaStock](https://github.com/yeongjinjoo/koreastock) | Alpha Desk에서 입력한 계획에 따라 주문을 검사하고, KS Manager가 보고 금액을 다시 계산합니다. [모의 주문 실험](https://yeongjinjoo.github.io/koreastock/) |
| [Data Analysis Studio](https://github.com/yeongjinjoo/data-analysis-studio) | 229개 시군구의 주거화재 위험도를 비교했습니다. 검수 중 피해액 단위와 시설 분류를 정정했습니다. [지역별 비교](https://yeongjinjoo.github.io/data-analysis-studio/) |
| [My Radar](https://github.com/yeongjinjoo/my-radar-public) | 채용공고·논문·공시를 주기적으로 확인하고 달라진 내용과 원문 근거를 전달합니다. [검색 품질 테스트](https://github.com/yeongjinjoo/my-radar-public/blob/main/tests/relevance.test.mjs) |
| [AI Learning Blog](https://github.com/yeongjinjoo/ai-learning-blog) | 비전공자용 AI 수업 11편을 제작하고, 검색어 유형별 노출을 비교해 제목 수정 방향을 정했습니다. [수업 읽기](https://yeongjinjoo.github.io/ai-learning-blog/) |
| [Company Agent](https://github.com/yeongjinjoo/company-agent) | 기업 문서를 만들 때 자료 분석, 초안 작성, 검수 담당자가 주고받을 정보와 절차를 정했습니다. [검토 규칙](https://github.com/yeongjinjoo/company-agent/blob/main/workflow.md) |
| [자리봄](https://github.com/yeongjinjoo/jaribom) | 매진 열차를 확인할 때 늦게 도착한 응답을 제외하고 중복 알림을 차단합니다. [빈자리 알림 체험](https://yeongjinjoo.github.io/jaribom/) |

## 네이버 블로그 최근 글

[전체 글을 주제별로 보기](https://github.com/yeongjinjoo/ai-learning-blog#readme) · [네이버 블로그](https://blog.naver.com/study_611) · [도해와 퀴즈](https://yeongjinjoo.github.io/ai-learning-blog/)

<!-- latest -->
- 2026-12-22 · [도서관에서 책 찾듯이 문장을 읽는 AI셀프 어텐션과 멀티헤드 어텐션(AI입문 11편)-마무리](https://blog.naver.com/study_611/224527140520)
- 2026-12-22 · [문제를 풀 때마다 오픈북을 다시 펴는 AI어텐션과 트랜스포머(Transformer)(AI 입문 10편)](https://blog.naver.com/study_611/224527122759)
- 2026-12-21 · [［AI와 철학적 대화］ 전원이 꺼지면 멈추는 두 존재: 원자에서 시작해 '행성급 컴퓨터'의 끝까지](https://blog.naver.com/study_611/224525058628)
- 2026-09-08 · [순환신경망 RNN 쉽게, seq2seq 장기의존성 (AI 입문 9편)](https://blog.naver.com/study_611/224405198962)
- 2026-09-07 · [합성곱 신경망 쉽게, DCGAN CycleGAN (AI 입문 8편)](https://blog.naver.com/study_611/224404051265)
<!-- /latest -->

## 결과를 다시 확인하는 방법

**목표와 기준 설정 → 구현·분석 → 별도 검토 → 수정 후 재검사 → 직접 최종 판단**

- **코드로 다시 계산합니다.** [KS Manager](https://github.com/yeongjinjoo/koreastock/blob/main/ks_manager.py)는 매매 코드를 불러오지 않고 원본 기록을 읽기 전용으로 조회합니다. [모의 테스트](https://github.com/yeongjinjoo/koreastock/blob/main/tests/test_flow.py)에서 보고서에 1원 오차를 넣어 탐지 여부를 확인합니다.
- **서로 다른 관점으로 검토합니다.** [Blog Manager](https://github.com/yeongjinjoo/ai-learning-blog/tree/main/blog_manager)에서는 주제 조사, 글 진단, 성과 분석을 세 역할로 나눴습니다. 비교형 검색어가 세 쌍 중 한 쌍에서만 앞서 제목 일괄 변경을 보류했습니다.
- **분석 결과를 화면까지 대조합니다.** [집계 검증 코드](https://github.com/yeongjinjoo/data-analysis-studio/blob/main/validate.py)는 지역별 점수를 재계산한 뒤 웹 데모의 표시 값과 건수를 확인합니다.

## 분야별 프로젝트

| 분야 | 프로젝트와 핵심 질문 |
|---|---|
| 머신러닝 · CRM | [R 분석 4건](https://github.com/yeongjinjoo/machine-learning-portfolio) · 정확도 90.8%인 모델이 실제 반응 고객 114명 중 75명을 놓쳤다면 어떤 지표를 봐야 할까요? |
| 콘텐츠 자동화 | [This Week in AI](https://github.com/yeongjinjoo/ai-trend-archive) · 같은 조사 자료를 네 언어의 뉴스레터와 카드뉴스로 어떻게 구성할까요? [뉴스레터 74편](https://yeongjinjoo.github.io/ai-trend-archive/) |
| 접근성 | [애니원 톡](https://github.com/yeongjinjoo/upstage-kiosk) · 고령층이 메뉴 사진을 한 번만 입력하고 가격을 이어서 물어볼 수 있을까요? |
| 개인화 서비스 | [오늘쓸모](https://github.com/yeongjinjoo/today-sense-public) · 생활 유형과 난이도에 꼭 맞는 콘텐츠가 없으면 무엇을 보여 줄까요? |

## 사용 도구와 공개 범위

- **데이터 분석**　Python · R · SQL · pandas · scikit-learn
- **서비스 개발**　FastAPI · React · JavaScript · Node.js · SQLite
- **설계와 검증**　Claude Code · Codex · pytest · Node.js Test Runner

문제 정의와 검토 기준, 최종 판단은 직접 맡고 구현과 검토 과정에서 AI를 활용했습니다. 각 저장소에 기존 프로젝트와 공개용 예제의 범위를 구분해 적었습니다. 실제 거래·개인별 정보·기업 내부 자료를 다루는 기능은 가상 입력과 집계 결과로 재구성했습니다.
