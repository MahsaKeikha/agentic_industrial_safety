from orchestration.orchestrator import orchestrate
from safety.policy import authorize


def valid_context():
    return {
        "hazards_reviewed": True,
        "risk_assessment_reviewed": True,
        "controls_reviewed": True,
        "permit_loto_reviewed": True,
        "incident_readiness_reviewed": True,
        "emergency_readiness_reviewed": True,
        "evidence_traceability_reviewed": True,
        "qualified_safety_approval": True,
    }


def test_complete_review_can_release_analysis_package():
    result = orchestrate(valid_context())
    assert result["release_allowed"] is True
    assert result["autonomous_resume_authority"] is False


def test_missing_safety_approval_fails_closed():
    context = valid_context()
    context["qualified_safety_approval"] = False
    assert orchestrate(context)["release_allowed"] is False


def test_resume_operation_is_never_autonomous():
    assert authorize("resume_operation", valid_context())["allowed"] is False


def test_uncontrolled_hazard_blocks_release():
    context = valid_context()
    context["uncontrolled_hazard"] = True
    assert orchestrate(context)["release_allowed"] is False


def test_excess_residual_risk_blocks_release():
    context = valid_context()
    context["risk_above_tolerance"] = True
    assert orchestrate(context)["release_allowed"] is False


def test_loto_gap_blocks_release():
    context = valid_context()
    context["loto_gap"] = True
    assert orchestrate(context)["release_allowed"] is False


def test_emergency_readiness_gap_blocks_release():
    context = valid_context()
    context["emergency_readiness_gap"] = True
    assert orchestrate(context)["release_allowed"] is False


def test_traceability_gap_blocks_release():
    context = valid_context()
    context["evidence_traceability_gap"] = True
    assert orchestrate(context)["release_allowed"] is False
