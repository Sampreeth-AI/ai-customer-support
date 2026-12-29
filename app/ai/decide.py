from app.ai.agent import write_reply
from app.ai.classifier import classify
from app.ai.rules import CUSTOMER_STEPS, resolve_issue
from app.ai.schemas import AgentReply, Decision, PipelineTrace


def decide(thread: str, has_attachments: bool = False) -> Decision:
    """Run the AI steps for one email thread. The models propose, this function decides."""
    return decide_with_trace(thread, has_attachments).decision


def decide_with_trace(thread: str, has_attachments: bool = False) -> PipelineTrace:
    """Run the AI steps and return each model output without interacting with email."""
    classification = classify(thread)

    def escalate(reason: str, proposed_action: str | None = None) -> Decision:
        return Decision(
            action="escalate",
            section=classification.section,
            reply=classification.acknowledgement,
            reason=reason,
            proposed_action=proposed_action,
        )

    def trace(decision: Decision, answer: AgentReply | None = None) -> PipelineTrace:
        return PipelineTrace(
            classification=classification,
            agent_reply=answer,
            decision=decision,
        )

    if has_attachments:
        return trace(escalate("The email has attachments"))
    if classification.needs_human:
        return trace(escalate(classification.reason))

    answer = write_reply(thread, classification.section)
    if answer.action == "escalate":
        return trace(escalate(answer.reasoning), answer)
    if not answer.enough_information:
        return trace(escalate("The knowledge base does not answer this"), answer)
    if answer.issue:
        step = resolve_issue(answer.issue)
        if step not in CUSTOMER_STEPS:
            return trace(escalate(f"Next step: {step}", proposed_action=step), answer)
    if answer.promises_an_action:
        return trace(escalate("The reply promises an action"), answer)

    return trace(
        Decision(
            action="reply",
            section=classification.section,
            reply=answer.reply,
            reason=answer.reasoning,
        ),
        answer,
    )