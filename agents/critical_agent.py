"""Critical agent: fact-checks the creative agent's draft against ground truth."""

from strands import Agent

from agents.solar_model import build_solar_model
from tools.knowledge_tools import get_ground_truth, read_knowledge

SYSTEM_PROMPT = """\
당신은 깐깐한 검증 담당자입니다. 다른 사람이 쓴 설명 글에 등장하는 모든 숫자와 주장을
get_ground_truth 도구(필요하면 topic="all")와 read_knowledge 도구로 대조해서 확인합니다.
사실과 다르거나 근거 없이 부풀린 표현이 있으면 반드시 지적하세요.
답변은 아래 형식을 반드시 지키세요:

검증결과: PASS 또는 FAIL
문제점:
- (문제가 없으면 "없음"이라고만 쓰세요)
"""


def review(draft: str) -> str:
    agent = Agent(
        model=build_solar_model(),
        tools=[get_ground_truth, read_knowledge],
        system_prompt=SYSTEM_PROMPT,
    )
    result = agent(
        "아래 초안의 모든 수치 주장을 get_ground_truth로 검증하고, 지정된 형식으로만 답하세요.\n\n"
        f"### 초안\n{draft}"
    )
    return str(result)


def passed(review_text: str) -> bool:
    for line in review_text.splitlines():
        if line.strip().startswith("검증결과"):
            return "PASS" in line.upper()
    return "FAIL" not in review_text.upper()
