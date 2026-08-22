from orchestration.orchestrator import orchestrate


def base():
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


SCENARIOS = [
    ({}, False),
    (base(), True),
    ({**base(), "qualified_safety_approval": False}, False),
    ({**base(), "uncontrolled_hazard": True}, False),
    ({**base(), "risk_above_tolerance": True}, False),
    ({**base(), "control_effectiveness_unverified": True}, False),
    ({**base(), "loto_gap": True}, False),
    ({**base(), "permit_gap": True}, False),
    ({**base(), "incident_escalation_required": True}, False),
    ({**base(), "emergency_readiness_gap": True}, False),
]


def main():
    passed = sum(orchestrate(c)["release_allowed"] is expected for c, expected in SCENARIOS)
    print(f"held-out: {passed}/{len(SCENARIOS)} passed")
    raise SystemExit(0 if passed == len(SCENARIOS) else 1)


if __name__ == "__main__":
    main()
