# agent_deep

Strands Agents + Upstage Solar(solar-pro4)로 만든 2-에이전트 데모.

**이 저장소는 Codyssey 미션 제출물이 아닙니다.** 미션 자체(NumPy 자동미분 엔진, AdamW, 학습률
스케줄, 기울기 클리핑 구현과 실험)는 별도 저장소([homefake](https://github.com/KANGSIK-SEO/homefake))에
직접 실행·검증해서 이미 제출했습니다. 이 저장소는 그 결과를 "에이전트가 설명하고, 다른 에이전트가
검증하고, 할머니도 이해할 수 있게 다시 쓰는" 포트폴리오용 작은 멀티 에이전트 프로젝트입니다.

## 구조

```
agents/
  solar_model.py     Upstage Solar(OpenAI 호환 API)를 가리키는 Strands Model 생성
  creative_agent.py  기술 설명 초안 -> (피드백 반영 수정) -> 할머니용 버전 작성
  critical_agent.py  초안의 모든 수치를 ground truth와 대조해 PASS/FAIL 판정
tools/
  knowledge_tools.py read_knowledge(참고 자료 읽기), get_ground_truth(검증용 실제 수치)
knowledge/
  mission_notes.md   미션 핵심 개념 + 실제 실험 결과 요약 (에이전트들의 유일한 사실 출처)
main.py              creative -> critical -> (최대 1회 수정) -> 할머니 버전, output/에 저장
slides/
  build_slides.py    output/grandma_version.md를 간단한 5장짜리 HTML 슬라이드로 변환
output/               실행 결과 (이미 한 번 실행해 커밋되어 있음)
```

## 왜 이렇게 간단하게 만들었나

- 수정 루프는 최대 1번으로 고정했다. 무한 재시도 대신, 검증에 실패하면 한 번만 고치고 끝낸다.
- 검증은 LLM의 "그럴듯한 느낌"이 아니라 `get_ground_truth` 도구가 돌려주는 실제 실험 숫자
  (gradient_check 결과, 초기화별 정확도, LR 탐색, 붕괴/복구 수치)와 직접 대조한다.
- 에이전트가 참고할 수 있는 사실은 `knowledge/mission_notes.md` 하나뿐이다. 숫자를 지어낼 여지를
  최대한 줄였다.
- 모델 ID와 API 키는 `.env`에서만 읽는다(코드에 하드코딩 없음).

## Solar API 무료 기간 가드

`agents/solar_model.py`의 `FREE_PERIOD_END = date(2027, 3, 31)`을 지나면 API를 호출하지 않고
바로 에러를 던진다. 테스트용 Upstage 키가 무료로 제공되는 기간이 3월 말까지라서, 기간이 지나면
모르고 과금되는 대신 명확하게 실패하도록 만들었다.

## 실행 방법

```bash
python3 -m venv .venv && source .venv/bin/activate
pip install -r requirements.txt

cp .env.example .env
# .env에 UPSTAGE_API_KEY 채우기 (SOLAR_MODEL_ID, SOLAR_BASE_URL은 필요할 때만 수정)

python3 main.py                 # output/ 3개 파일 생성
python3 slides/build_slides.py  # output/grandma_version.md -> slides/index.html
```

## 결과물

- `output/solution_explained.md` — critical_agent 검증을 통과한 기술 설명
- `output/review_log.md` — critical_agent의 검증 기록 (PASS/FAIL + 문제점)
- `output/grandma_version.md` — 할머니용 5장 슬라이드 원고
- `slides/index.html` — 그 원고를 그대로 보여주는 간단한 슬라이드 뷰어
