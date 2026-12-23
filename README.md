# 데이터 분석 · 검증 · AI 자동화

경영정보와 통계를 공부하며 데이터를 의사결정으로 연결하는 프로젝트를 만들었습니다. 지표를 계산하는 과정과 결과를 검증하는 근거를 함께 남깁니다.

![주거화재 집계, 모의 주문 보고서 오차, 고객 반응 분류의 검증 사례](portfolio.svg)

## 대표 프로젝트 4개

| 프로젝트 | 보여 주는 역량 | 먼저 볼 결과 |
|---|---|---|
| [Data Analysis Studio](https://github.com/yeongjinjoo/data-analysis-studio) | 공공데이터 집계·지역 비교·시각화·데이터 품질 검수 | [229개 시군구 주거화재 지도](https://yeongjinjoo.github.io/data-analysis-studio/)와 [수치 검증 코드](https://github.com/yeongjinjoo/data-analysis-studio/blob/main/validate.py) |
| [Machine Learning Portfolio](https://github.com/yeongjinjoo/machine-learning-portfolio) | R 기반 분류·텍스트 분석·앙상블·추천과 평가 지표 해석 | 정확도 90.8%인 CRM 모델에서 반응 고객 114명 중 75명을 놓친 이유 |
| [KoreaStock × Alpha Desk](https://github.com/yeongjinjoo/koreastock) | Python·SQLite 데이터 처리·업무 규칙·독립 감사 | [모의 주문과 1원 차이 탐지](https://yeongjinjoo.github.io/koreastock/) |
| [My Radar](https://github.com/yeongjinjoo/my-radar-public) | 자료 수집·중복 제거·변화 감지·관련성 평가 | [검색 품질 테스트](https://github.com/yeongjinjoo/my-radar-public/blob/main/tests/relevance.test.mjs)와 원문 근거를 보존하는 흐름 |

이 프로필 저장소까지 포함해 핵심 구성을 5개로 정리했습니다. 작은 서비스와 학습 자료는 관련 프로젝트의 하위 폴더에서 볼 수 있습니다.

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
