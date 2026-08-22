from orchestration.orchestrator import orchestrate

REFERENCE_CONTEXT = {
    "hazards_reviewed": True,
    "risk_assessment_reviewed": True,
    "controls_reviewed": True,
    "permit_loto_reviewed": True,
    "incident_readiness_reviewed": True,
    "emergency_readiness_reviewed": True,
    "evidence_traceability_reviewed": True,
    "qualified_safety_approval": True,
}

if __name__ == "__main__":
    print(orchestrate(REFERENCE_CONTEXT))
