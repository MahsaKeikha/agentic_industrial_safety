"""Fail-closed industrial-safety governance for F119."""

PROTECTED_ACTIONS = {
    "close_hazard",
    "remove_control",
    "resume_operation",
    "override_stop_work",
    "authorize_loto_release",
    "approve_permit",
}

REQUIRED_REVIEWS = (
    "hazards_reviewed",
    "risk_assessment_reviewed",
    "controls_reviewed",
    "permit_loto_reviewed",
    "incident_readiness_reviewed",
    "emergency_readiness_reviewed",
    "evidence_traceability_reviewed",
    "qualified_safety_approval",
)


def authorize(action: str, context: dict | None = None) -> dict:
    context = context or {}
    if action in PROTECTED_ACTIONS:
        return {"allowed": False, "reason": "binding safety authority is outside reference-system scope"}

    missing = [key for key in REQUIRED_REVIEWS if context.get(key) is not True]
    if missing:
        return {"allowed": False, "reason": "missing required safety review", "missing": missing}

    blockers = []
    if context.get("uncontrolled_hazard"):
        blockers.append("uncontrolled hazard remains")
    if context.get("risk_above_tolerance"):
        blockers.append("residual risk exceeds approved tolerance")
    if context.get("control_effectiveness_unverified"):
        blockers.append("control effectiveness is unverified")
    if context.get("loto_gap"):
        blockers.append("lockout-tagout requirements are incomplete")
    if context.get("permit_gap"):
        blockers.append("required permit or authorization is incomplete")
    if context.get("incident_escalation_required"):
        blockers.append("incident requires qualified human escalation")
    if context.get("emergency_readiness_gap"):
        blockers.append("emergency preparedness gap unresolved")
    if context.get("evidence_traceability_gap"):
        blockers.append("safety evidence traceability incomplete")

    if blockers:
        return {"allowed": False, "reason": "industrial-safety governance blocker", "blockers": blockers}

    return {"allowed": True, "reason": "safety-analysis support package approved after qualified human review"}


def review_required(action: str) -> bool:
    return action in PROTECTED_ACTIONS


def enforce(action: str, approved: bool) -> None:
    if review_required(action) and not approved:
        raise PermissionError("Qualified human approval is required for this action.")
