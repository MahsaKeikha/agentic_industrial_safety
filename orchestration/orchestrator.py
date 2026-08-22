from AGENTS.hazard_agent import run as a1
from AGENTS.risk_agent import run as a2
from AGENTS.control_agent import run as a3
from AGENTS.incident_agent import run as a4
from AGENTS.compliance_agent import run as a5
from safety.policy import authorize


def orchestrate(context: dict) -> dict:
    results = [agent(context) for agent in (a1, a2, a3, a4, a5)]
    governance = authorize("safety_analysis_release", context)
    return {
        "system": "F119",
        "results": results,
        "governance": governance,
        "release_allowed": governance["allowed"],
        "human_safety_review_required": True,
        "autonomous_resume_authority": False,
        "autonomous_hazard_closure_authority": False,
    }
