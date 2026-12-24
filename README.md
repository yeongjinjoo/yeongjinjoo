# 데이터 분석과 생성형 AI 업무 자동화

경영정보와 통계를 공부하며 **어떤 지표로 판단할지, 어떤 업무를 AI에 맡길지, 결과를 어떻게 검증할지**를 다뤘습니다. Python·SQL·R로 데이터를 분석하고 Claude와 Solar를 활용해 반복 검색과 문서 읽기를 자동화하는 프로젝트를 만들었습니다.

## 데이터 분석 | 지표 설계부터 의사결정까지

| 프로젝트 | 분석 질문과 결과 | 직접 확인하기 |
|---|---|---|
| [Data Analysis Studio](https://github.com/yeongjinjoo/data-analysis-studio) · Python, 시각화 | 전국 화재 194,105건에서 주거화재 52,830건을 분리하고 229개 시군구의 발생 빈도와 인명피해를 비교했습니다. | [위험도 지도](https://yeongjinjoo.github.io/data-analysis-studio/) · [수치 검증](https://github.com/yeongjinjoo/data-analysis-studio/blob/main/validate.py) |
| [Machine Learning Portfolio](https://github.com/yeongjinjoo/machine-learning-portfolio) · R, CRM 분석 | 고객 반응 예측 정확도는 90.8%였지만 재현율은 34.2%였습니다. 캠페인 대상을 정할 때 놓치는 고객과 연락 비용을 함께 고려했습니다. | [SVM 분석](https://github.com/yeongjinjoo/machine-learning-portfolio/blob/main/crm.R) |
| [KoreaStock](https://github.com/yeongjinjoo/koreastock) · SQL, 데이터 품질 관리 | 모의 주문 원장에서 승인액을 독립적으로 재계산해 보고서의 1원 오차를 탐지했습니다. | [모의 실험](https://yeongjinjoo.github.io/koreastock/) · [SQLite 감사 코드](https://github.com/yeongjinjoo/koreastock/blob/main/ks_manager.py) |

![주거화재 집계, 모의 주문 보고서 오차, 고객 반응 분류의 검증 사례](portfolio.svg)

## AI 활용 | 모델에 맡긴 작업과 검증 방법

### [My Radar](https://github.com/yeongjinjoo/my-radar-public) · Claude API와 검색 자동화

“수도권 신입 기획 공고를 매주 알려줘”라는 요청을 JSON Schema에 맞춰 [검색 조건 8개](https://github.com/yeongjinjoo/my-radar-public/blob/main/server/requests.mjs)로 변환합니다. 모델 호출에 실패하면 규칙으로 처리합니다. [제목 표본 평가](https://github.com/yeongjinjoo/my-radar-public/blob/main/tests/relevance.test.mjs)에서 동의어를 적용하자 필터가 찾아낸 관련 제목이 81건에서 95건으로 늘었습니다.

### [애니원 톡](https://github.com/yeongjinjoo/machine-learning-portfolio/tree/main/examples/kiosk) · Upstage 문서 분석 API와 Solar

키오스크 메뉴판 사진을 구조화하고 Solar가 메뉴와 가격을 정리하도록 했습니다. 앞선 답변을 후속 질문에 전달합니다. 공개판에서는 가상 메뉴와 대체 함수로 대화 흐름과 최저가 판정을 확인할 수 있습니다.

### [Company Agent](https://github.com/yeongjinjoo/data-analysis-studio/tree/main/examples/document-qa) · AI 문서 작성과 품질 검수

자료 분석·초안 작성·검토 역할을 나누고 주장마다 근거를 연결하도록 설계했습니다. Python으로 ‘24건’이 ‘24명’으로 바뀐 오류를 찾고, 문맥에 맞게 쓰였는지는 사람이 최종 검토합니다.

## 분석 내용을 설명하는 연습

[AI 입문 도해·퀴즈 11편](https://yeongjinjoo.github.io/data-analysis-studio/learning/) · [학습 블로그와 편집 검토](https://github.com/yeongjinjoo/data-analysis-studio/tree/main/learning/ai-blog) · [다국어 뉴스레터 74편](https://yeongjinjoo.github.io/data-analysis-studio/newsletters/)

<!-- latest -->
- 2026-12-22 · [도서관에서 책 찾듯이 문장을 읽는 AI셀프 어텐션과 멀티헤드 어텐션(AI입문 11편)-마무리](https://blog.naver.com/study_611/224527140520)
- 2026-12-22 · [문제를 풀 때마다 오픈북을 다시 펴는 AI어텐션과 트랜스포머(Transformer)(AI 입문 10편)](https://blog.naver.com/study_611/224527122759)
- 2026-12-21 · [［AI와 철학적 대화］ 전원이 꺼지면 멈추는 두 존재: 원자에서 시작해 '행성급 컴퓨터'의 끝까지](https://blog.naver.com/study_611/224525058628)
- 2026-09-08 · [순환신경망 RNN 쉽게, seq2seq 장기의존성 (AI 입문 9편)](https://blog.naver.com/study_611/224405198962)
- 2026-09-07 · [합성곱 신경망 쉽게, DCGAN CycleGAN (AI 입문 8편)](https://blog.naver.com/study_611/224404051265)
<!-- /latest -->

## 작업 방식

문제와 판단 기준을 정하고, 구현한 결과를 별도 코드나 검토 과정으로 다시 확인합니다. 화재 분석에서는 피해액 단위와 시설 분류를 정정했고, 거래 데모에서는 원본 기록을 읽기 전용으로 조회해 보고 금액을 다시 계산했습니다.

Python · R · SQLite · JavaScript를 사용합니다. 문제 정의와 검토 기준, 최종 판단은 직접 맡고 구현과 검토 과정에서 AI를 활용했습니다. 공개 자료에는 집계 결과와 가상 입력을 사용하며, 각 프로젝트에 재현 범위와 한계를 적었습니다.
