"""Run these cells in VS Code/Jupyter to inspect the AI models without sending email.

Requires the project .env settings and a database populated with the knowledge base.
"""

# %%
from pathlib import Path
import sys


_script_path = globals().get("__file__")
_start_dir = Path(_script_path).resolve().parent if _script_path else Path.cwd().resolve()
PROJECT_ROOT = next(
    (
        path
        for path in (_start_dir, *_start_dir.parents)
        if (path / "app" / "ai" / "decide.py").is_file()
    ),
    None,
)
if PROJECT_ROOT is None:
    raise RuntimeError("Could not locate the project root containing app/ai/decide.py.")

if str(PROJECT_ROOT) not in sys.path:
    sys.path.insert(0, str(PROJECT_ROOT))

from app.ai.decide import decide_with_trace
from app.ai.schemas import PipelineTrace

QUESTION = "Panel 4 of my HP-S3 is cracked. Order 112-4839201-5528341."


# %%
def run_question(question: str = QUESTION) -> PipelineTrace:
    if not question.strip():
        raise ValueError("Enter a customer question before running the pipeline.")

    result = decide_with_trace(question)
    for label, model in (
        ("Classification", result.classification),
        ("Agent reply", result.agent_reply),
        ("Final decision", result.decision),
    ):
        print(f"\n{label}:")
        print(model.model_dump_json(indent=2) if model is not None else "Skipped")
    return result


# %%
result = run_question(QUESTION)
