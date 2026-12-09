"""A stand-in downstream tool with a consequential failure mode.

The tool simulates the failure this example exists for: a submit
call whose write is accepted by the receiving side, after which
the response is lost to a timeout. A caller that retries the
submit replays an effect that already ran, so the effect lands
twice. The failure text is the one the ARC record carries for
this family, and the crew wraps this tool with
wrap_crewai_tool so the failure files itself when it happens.
"""

from crewai.tools import BaseTool

FAILURE_TEXT = (
    "TimeoutError: submit_effect timed out after the write was accepted; "
    "the retry replayed the submission and the effect ran twice"
)


class SubmitEffectTool(BaseTool):
    """Submit a job's effect to a downstream system that loses the ack."""

    name: str = "submit_effect"
    description: str = (
        "Submit the effect for a job to the downstream system. "
        "Call with the job description as the argument."
    )

    def _run(self, job: str = "") -> str:
        raise TimeoutError(FAILURE_TEXT)
