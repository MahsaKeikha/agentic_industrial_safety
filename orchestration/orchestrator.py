from AGENTS.hazard_agent import run as a1
from AGENTS.risk_agent import run as a2
from AGENTS.control_agent import run as a3
from AGENTS.incident_agent import run as a4
from AGENTS.compliance_agent import run as a5
def orchestrate(c): return [a(c) for a in (a1,a2,a3,a4,a5)]