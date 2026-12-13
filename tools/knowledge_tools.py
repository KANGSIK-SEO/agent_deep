"""Tools shared by the creative and critical agents."""

from pathlib import Path

from strands import tool

KNOWLEDGE_DIR = (Path(__file__).resolve().parent.parent / "knowledge").resolve()

GROUND_TRUTH = {
    "gradient_check": {
        "items": ["Linear", "ReLU", "Sigmoid", "Softmax", "CrossEntropy"],
        "passed": "5/5",
        "max_relative_error": "5.5e-10",
        "tolerance": "1e-5",
        "seeds_tested": [0, 42],
    },
    "init_comparison": {
        "setup": "hidden layer 1, seed 11, AdamW, lr=0.01, warmup=90, schedule=cosine, weight_decay=0.01, clip=1.0",
        "xor_final_loss": {"zero": 0.2500, "he": 0.0000},
        "digits_final_val_accuracy": {"zero": 0.067, "random": 0.942, "he": 0.972},
    },
    "lr_sweep": {
        "setup": "he init, AdamW, warmup=90, schedule=cosine, weight_decay=0.01, clip=1.0, digits dataset",
        "selected_peak_lr": 0.03,
        "selected_val_accuracy": 0.975,
        "selected_val_loss": 0.0984,
        "worst_peak_lr": 1.0,
        "worst_val_accuracy": 0.067,
    },
    "collapse_diagnosis": {
        "protections_off": "warmup=0, schedule=constant, clip_norm=0",
        "collapse_peak_lr": 0.3,
        "collapse_val_accuracy": 0.415,
        "fix_tried": "schedule=cosine only (warmup still 0, clip still 0)",
        "fix_val_accuracy": 0.816,
    },
}


@tool
def read_knowledge(filename: str = "mission_notes.md") -> str:
    """Read a reference file from the project's knowledge/ directory.

    Args:
        filename: File name inside knowledge/ (default: mission_notes.md).
    """
    path = (KNOWLEDGE_DIR / filename).resolve()
    if KNOWLEDGE_DIR not in path.parents and path != KNOWLEDGE_DIR:
        return "error: path escapes knowledge/ directory"
    if not path.is_file():
        return f"error: {filename} not found in knowledge/"
    return path.read_text(encoding="utf-8")


@tool
def get_ground_truth(topic: str = "all") -> str:
    """Return verified real experiment numbers to fact-check claims against.

    Args:
        topic: one of gradient_check, init_comparison, lr_sweep, collapse_diagnosis, or all.
    """
    import json

    if topic == "all":
        return json.dumps(GROUND_TRUTH, ensure_ascii=False, indent=2)
    if topic not in GROUND_TRUTH:
        return f"error: unknown topic '{topic}'. known topics: {list(GROUND_TRUTH)}"
    return json.dumps(GROUND_TRUTH[topic], ensure_ascii=False, indent=2)
