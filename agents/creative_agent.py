"""Creative agent: writes the technical explanation, then a grandma-friendly version."""

from strands import Agent

from agents.solar_model import build_solar_model
from tools.knowledge_tools import read_knowledge

SYSTEM_PROMPT = """\
당신은 딥러닝을 쉽게 설명하는 한국어 기술 작가입니다.
"NumPy 자동미분 엔진" 프로젝트를 설명하는 글을 씁니다.
글을 쓰기 전에 read_knowledge 도구로 knowledge/mission_notes.md를 반드시 먼저 읽고,
그 안의 개념과 실제 수치만 사용하세요. 모르는 숫자를 지어내지 마세요.
"""


def _agent() -> Agent:
    return Agent(
        model=build_solar_model(),
        tools=[read_knowledge],
        system_prompt=SYSTEM_PROMPT,
    )


def draft_technical_explanation() -> str:
    agent = _agent()
    result = agent(
        "knowledge/mission_notes.md를 읽고, 이 프로젝트(자동미분 엔진 + AdamW + 학습률 스케줄"
        " + 기울기 클리핑)를 설명하는 기술 문서를 한국어 마크다운으로 작성하세요. 구성: "
        "1) 무엇을 왜 만들었는지, 2) 핵심 개념 4~5개를 각각 2~3문장으로, 3) 실제로 나온 결과 "
        "수치를 표 또는 목록으로, 4) 가장 흥미로운 발견(예: Zero 초기화 실패, 높은 학습률 붕괴) "
        "한 단락. 700자 내외로 간결하게."
    )
    return str(result)


def revise_with_feedback(draft: str, feedback: str) -> str:
    agent = _agent()
    result = agent(
        "아래는 당신이 쓴 초안과, 검증 담당 에이전트가 남긴 피드백입니다. "
        "피드백에서 지적된 부분만 고쳐서 전체 문서를 다시 출력하세요. "
        "숫자는 반드시 knowledge/mission_notes.md 또는 get_ground_truth 기준과 일치해야 합니다.\n\n"
        f"### 초안\n{draft}\n\n### 피드백\n{feedback}"
    )
    return str(result)


def write_grandma_version(approved_text: str) -> str:
    agent = _agent()
    result = agent(
        "아래는 검증을 통과한 기술 설명입니다. 이것을 전혀 컴퓨터를 모르는 할머니도 이해할 수 있게 "
        "비유를 섞어 아주 쉬운 한국어로 다시 써주세요. 전문 용어(가중치, 기울기, 역전파 등)는 "
        "쓰지 말고 일상적인 비유로 바꾸세요. 아래 형식을 반드시 지키세요(슬라이드 5장):\n\n"
        "## 슬라이드: <제목>\n<한두 문장 설명>\n\n"
        "(이 블록을 5번, 제목과 설명만 바꿔서 반복. 1장은 '이게 뭐하는 거야?', 마지막 장은 "
        "'그래서 뭘 배웠어?'로 마무리)\n\n"
        f"### 검증된 기술 설명\n{approved_text}"
    )
    return str(result)
