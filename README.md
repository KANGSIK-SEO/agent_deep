# agent_deep

Claude Code의 서브에이전트(Agent) 2개로 만든 아주 작은 데모: 하나는 쓰고, 하나는 검증한다.

**이 저장소는 Codyssey 미션 제출물이 아닙니다.** 미션 자체(NumPy 자동미분 엔진, AdamW, 학습률
스케줄, 기울기 클리핑 구현과 실험)는 별도 저장소([homefake](https://github.com/KANGSIK-SEO/homefake))에
직접 실행·검증해서 이미 제출했습니다. 이 저장소는 그 결과를 "한 에이전트가 설명하고, 다른 에이전트가
검증하고, 할머니도 이해할 수 있게 다시 쓰는" 작은 포트폴리오 데모입니다.

## 왜 이렇게 간단한가

처음에는 Upstage Solar API + Strands Agents SDK + Python으로 직접 호출하는 구조로 만들었다.
그런데 Claude Pro/Claude Code 자체에 서브에이전트 기능이 이미 있어서, 외부 API 키·SDK·
"OpenAI 호환 레이어" 같은 걸 전부 걷어내고 Claude Code의 Agent 호출 두 번으로 똑같은 걸
할 수 있었다. 그래서 외부 의존성 없이 이 구조로 다시 만들었다.

- **creative agent**: `knowledge/mission_notes.md`의 개념과 실제 수치만 가지고 기술 설명을 쓴다.
- **critical agent**: 같은 수치(ground truth)와 초안을 대조해서 숫자·주장이 맞는지 확인하고
  PASS/FAIL과 문제점을 남긴다. (이번 실행에서는 PASS — `output/review_log.md` 참고)
- **creative agent**: 승인된 설명을 할머니도 이해할 수 있는 5장짜리 쉬운 버전으로 다시 쓴다.

API 키도, 패키지 설치도, `.env`도 필요 없다. Claude Code 안에서 역할을 나눠 두 번 호출한 게 전부다.

## 구조

```
knowledge/mission_notes.md   미션 핵심 개념 + 실제 실험 결과 요약 (유일한 사실 출처)
output/solution_explained.md critical agent 검증을 통과한 기술 설명
output/review_log.md         critical agent의 검증 기록 (PASS/FAIL + 문제점)
output/grandma_version.md    할머니용 5장 슬라이드 원고
slides/build_slides.py       grandma_version.md를 슬라이드 HTML로 바꾸는 순수 Python 스크립트 (의존성 없음)
slides/index.html            그 결과물 (브라우저로 바로 열면 됨)
```

## 슬라이드 다시 만들기

```bash
python3 slides/build_slides.py
```
