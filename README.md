# 경영·사업 전략과 AI·IT 기획

경영정보와 통계를 공부하며 **실적의 차이를 설명하는 분석**과 **반복 업무를 줄이는 서비스 기획**을 함께 해왔습니다. 개인 프로젝트와 분석 실습에서 지표를 정의하고, 업무 규칙을 코드로 구현하고, 결과가 틀릴 수 있는 조건을 테스트했습니다.

배달 주문을 분석할 때는 저녁 지연이 많은 이유를 물량과 지연율로 나눴습니다. 정보 수집을 자동화할 때는 검색 결과가 없는 날과 수집에 실패한 날을 구분했습니다. 두 경험을 통해 숫자를 보고 다음 행동을 정하려면 **어떤 과정에서 그 숫자가 만들어졌는지**까지 알아야 한다고 배웠습니다.

그래서 경영·사업 기획에서는 지표가 달라진 이유를 찾아 실행 과제를 정하고, AI·IT 기획에서는 그 과제를 현업이 반복해서 사용할 수 있는 도구로 만드는 일을 하고 싶습니다.

## 경영지원과 사업전략 | 지표와 검증 근거

| 분석 질문 | 확인한 결과 |
|---|---|
| [저녁에 배달 지연이 더 많은 이유는?](https://github.com/yeongjinjoo/data-analysis-studio) | 합성 주문 33,555건에서 저녁과 점심의 지연 격차 4,025건을 점심 지연율 기준으로 물량 효과 약 2,026건과 지연율 효과 약 1,999건으로 나눴습니다. |
| [고객 반응 모델의 정확도만 봐도 될까?](https://github.com/yeongjinjoo/machine-learning-portfolio) | R로 분석한 테스트 1,000건에서 정확도는 90.8%였지만 반응 고객 114명 중 39명만 찾아냈습니다. |
| [모의 주문 보고서와 원장이 일치할까?](https://github.com/yeongjinjoo/koreastock) | Python과 SQL로 SQLite 원장의 승인액을 다시 계산해 보고서에 넣은 1원 오차를 찾았습니다. |
| [지도와 집계표에 같은 수치가 표시될까?](https://github.com/yeongjinjoo/data-analysis-studio/blob/main/validate.py) | 주거화재 52,830건을 집계한 229개 시군구의 건수와 위험 점수를 지도 데이터와 대조했습니다. |

## AI·IT 기획 | 반복 업무를 어떻게 바꿨나

### [My Radar](https://github.com/yeongjinjoo/my-radar-public) · 정보 수집 자동화와 운영 설계

공고나 공시를 반복 검색하는 과정에서 새로 확인할 자료만 원문과 함께 받아볼 수 있도록 만들었습니다.

1. **요구사항 정의** — API 키를 설정하면 Claude가 자연어 요청을 검색 조건 8개로 변환합니다. 기본 설정에서는 규칙으로 조건을 제안하고 사용자가 확인한 후 등록합니다.
2. **시스템 설계** — [Node.js REST API](https://github.com/yeongjinjoo/my-radar-public/blob/main/server.mjs)에서 요청 해석과 등록을 분리했습니다. 모델 호출 한도에 도달하면 규칙으로 처리합니다.
3. **품질 평가** — 뉴스 제목 표본에서 동의어 적용 전후 검색 필터 재현율을 비교했습니다. 관련 제목 127건 중 찾아낸 건수가 81건에서 95건으로 늘었습니다.
4. **운영 관리** — [SQLite 집계](https://github.com/yeongjinjoo/my-radar-public/blob/main/server/store.mjs)로 최근 30일의 실행·실패·결과 건수와 사용자 평가를 요청별로 확인하게 했습니다.

### Python으로 확인한 두 가지 예외 상황

- **[문서 검수](https://github.com/yeongjinjoo/data-analysis-studio/tree/main/examples/document-qa)** — 초안의 숫자와 단위를 출처 문장과 대조해 ‘상담 24건’이 ‘24명’으로 바뀐 오류를 찾았습니다.
- **[가상 메뉴 안내](https://github.com/yeongjinjoo/machine-learning-portfolio/tree/main/examples/kiosk)** — 가격이 누락된 메뉴를 최저가 후보에서 제외했습니다. 별도 테스트에서는 대체 함수로 이전 답변이 후속 질문에 전달되는지 확인했습니다.

## 자동화와 웹 배포

| 구분 | 구현 내용 |
|---|---|
| 업무 자동화 | [GitHub Actions](https://github.com/yeongjinjoo/yeongjinjoo/blob/main/.github/workflows/blog.yml)로 Python 스크립트를 정기 실행해 공개 블로그 글 목록 갱신 |
| 웹 배포 | GitHub Pages에 [주거화재 지도](https://yeongjinjoo.github.io/data-analysis-studio/)와 [모의 주문 화면](https://yeongjinjoo.github.io/koreastock/) 배포 |

## 분석 내용을 설명하는 연습

[AI 입문 도해·퀴즈 11편](https://yeongjinjoo.github.io/data-analysis-studio/learning/) · [학습 블로그와 편집 검토](https://github.com/yeongjinjoo/data-analysis-studio/tree/main/learning/ai-blog) · [다국어 뉴스레터 74편](https://yeongjinjoo.github.io/data-analysis-studio/newsletters/)

<!-- latest -->
- 2026-12-22 · [도서관에서 책 찾듯이 문장을 읽는 AI셀프 어텐션과 멀티헤드 어텐션(AI입문 11편)-마무리](https://blog.naver.com/study_611/224527140520)
- 2026-12-22 · [문제를 풀 때마다 오픈북을 다시 펴는 AI어텐션과 트랜스포머(Transformer)(AI 입문 10편)](https://blog.naver.com/study_611/224527122759)
- 2026-12-21 · [［AI와 철학적 대화］ 전원이 꺼지면 멈추는 두 존재: 원자에서 시작해 '행성급 컴퓨터'의 끝까지](https://blog.naver.com/study_611/224525058628)
- 2026-09-08 · [순환신경망 RNN 쉽게, seq2seq 장기의존성 (AI 입문 9편)](https://blog.naver.com/study_611/224405198962)
- 2026-09-07 · [합성곱 신경망 쉽게, DCGAN CycleGAN (AI 입문 8편)](https://blog.naver.com/study_611/224404051265)
<!-- /latest -->
