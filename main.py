"""Orchestrates creative_agent -> critical_agent -> (optional revision) -> grandma version."""

from pathlib import Path

from agents import creative_agent, critical_agent

OUTPUT_DIR = Path(__file__).resolve().parent / "output"
MAX_REVISIONS = 1


def main() -> None:
    OUTPUT_DIR.mkdir(exist_ok=True)

    print("[creative] drafting technical explanation...")
    draft = creative_agent.draft_technical_explanation()

    review_text = ""
    for round_number in range(1, MAX_REVISIONS + 2):
        print(f"[critical] reviewing (round {round_number})...")
        review_text = critical_agent.review(draft)
        ok = critical_agent.passed(review_text)
        print(f"[critical] verdict: {'PASS' if ok else 'FAIL'}")
        if ok or round_number > MAX_REVISIONS:
            break
        print("[creative] revising based on feedback...")
        draft = creative_agent.revise_with_feedback(draft, review_text)

    print("[creative] writing grandma-friendly version...")
    grandma_text = creative_agent.write_grandma_version(draft)

    (OUTPUT_DIR / "solution_explained.md").write_text(draft, encoding="utf-8")
    (OUTPUT_DIR / "review_log.md").write_text(review_text, encoding="utf-8")
    (OUTPUT_DIR / "grandma_version.md").write_text(grandma_text, encoding="utf-8")

    print("\nSaved to output/: solution_explained.md, review_log.md, grandma_version.md")


if __name__ == "__main__":
    main()
