# F119 | Agentic Industrial Safety | L3 Gold Standard | v1.0

A governed five-agent reference architecture for industrial safety support across hazard identification, risk assessment, safeguard review, permit and lockout-tagout dependencies, incident readiness, emergency preparedness, evidence traceability, compliance review, and qualified human safety approval.

F119 is safety-support only. It can organize hazards, controls, risk evidence, incident information, and review packages, but it cannot autonomously close hazards, remove safeguards, resume operations, override stop-work authority, authorize LOTO release, or approve permits.

## Industrial safety lifecycle

```text
Work / Process Context
        -> Hazard Identification
        -> Risk Assessment
        -> Control Evaluation
        -> Permit and LOTO Review
        -> Incident and Emergency Readiness
        -> Compliance and Evidence Review
        -> Qualified Human Safety Approval
```

The workflow is fail closed. Uncontrolled hazards, residual risk above tolerance, unverified controls, permit or LOTO gaps, unresolved incidents, emergency-readiness gaps, incomplete traceability, or missing qualified approval prevent release.

## Five-agent architecture

| Agent | Responsibility | Core question |
|---|---|---|
| Hazard Agent | Identifies hazards, hazardous energy, exposure pathways, process deviations, and unsafe conditions | What can cause harm, and under what conditions? |
| Risk Agent | Assesses severity, likelihood, exposure, uncertainty, and residual risk | How significant is the risk before and after controls? |
| Control Agent | Reviews safeguards using the hierarchy of controls and verifies dependencies | Are controls appropriate, available, and effective? |
| Incident Agent | Structures incidents, near misses, escalation needs, lessons, and emergency implications | What happened or could happen, and what requires immediate escalation? |
| Compliance Agent | Reviews safety requirements, permits, evidence traceability, and readiness for qualified human approval | Is the safety support package complete enough for authorized human action? |

The agents support qualified safety judgment. They do not replace safety professionals, operators, engineers, supervisors, emergency responders, industrial hygienists, permit issuers, regulators, or authorized facility personnel.

## Repository structure

```text
AGENTS/
├── hazard_agent.py
├── risk_agent.py
├── control_agent.py
├── incident_agent.py
└── compliance_agent.py

SKILLS/
├── hazard_reasoning.py
├── risk_reasoning.py
├── control_reasoning.py
├── incident_reasoning.py
└── compliance_reasoning.py

TOOLS/
├── hazard_register.py
├── risk_matrix.py
├── control_register.py
├── incident_log.py
└── review_gate.py

orchestration/
memory/
observability/
evals/
benchmarks/
examples/
docs/
prompts/
config/
safety/
tests/
.github/workflows/ci.yml
run.py
pyproject.toml
README.md
```

The architecture separates safety reasoning from deterministic hazard, risk, control, incident, and governance records while keeping fail-closed authority boundaries explicit.

## Safety context and scope

A governed industrial-safety review should establish the actual work, equipment, process, people, energy sources, environment, and operating state before drawing conclusions.

Relevant context can include:

```text
facility
area
equipment
process
work_scope
operating_mode
personnel_exposed
contractors
energy_sources
chemicals
materials
work_at_height
confined_space
hot_work
line_break
lifting
mobile_equipment
electrical_work
maintenance_state
emergency_dependencies
```

Missing context should remain visible rather than being silently inferred.

## Hazard identification

`SKILLS/hazard_reasoning.py` and `TOOLS/hazard_register.py` support structured hazard identification.

Hazards can include:

- mechanical
- electrical
- thermal
- chemical
- pressure
- stored energy
- gravity
- fire and explosion
- noise
- vibration
- radiation
- biological
- ergonomic
- confined space
- work at height
- mobile equipment
- lifting and suspended loads
- process deviation
- human-machine interaction
- environmental exposure

The policy requires `hazards_reviewed` before release.

## Hazard register

A useful hazard record can preserve:

```text
hazard_id
source
scenario
initiating_event
persons_exposed
potential_consequence
existing_controls
control_owner
residual_risk
open_actions
evidence
review_state
```

A hazard is not considered resolved merely because it has been entered into a register.

## Hazard scenarios

Safety review should reason about scenarios rather than labels alone.

For example, "electrical hazard" may involve:

- exposed energized conductor
- arc flash
- unexpected energization
- induced voltage
- stored electrical energy
- backfeed
- failed isolation

A scenario-based description improves control selection and evidence review.

## Hazardous energy

Hazardous energy can include:

- electrical
- mechanical
- hydraulic
- pneumatic
- thermal
- chemical
- gravitational
- pressure
- stored spring energy
- rotating inertia

F119 should preserve all relevant energy sources and isolation dependencies rather than assuming one disconnect isolates the complete system.

## Risk assessment

`SKILLS/risk_reasoning.py` and `TOOLS/risk_matrix.py` support structured risk review.

A risk assessment can consider:

```text
severity
likelihood
frequency_of_exposure
probability_of_avoidance
number_of_people_exposed
uncertainty
existing_controls
control_reliability
residual_risk
```

The policy requires `risk_assessment_reviewed`.

`risk_above_tolerance` blocks release when residual risk exceeds the approved tolerance.

## Risk matrices

Risk matrices are prioritization aids, not physical laws.

F119 should avoid false precision and should preserve the rationale behind severity and likelihood judgments.

A low numerical score should not override a severe credible hazard that requires mandatory controls or specialist review.

## Initial and residual risk

The system should distinguish:

```text
initial risk -> before proposed controls
residual risk -> after verified controls
```

Residual risk should not be reduced on paper unless the control actually exists and its effectiveness is supported.

## Risk uncertainty

Safety assessments frequently contain uncertainty due to incomplete data, rare events, unfamiliar work, changing conditions, or uncertain control performance.

Uncertainty should be explicit and may justify conservative escalation.

## Hierarchy of controls

`SKILLS/control_reasoning.py` and `TOOLS/control_register.py` support safeguard evaluation.

The hierarchy of controls prioritizes:

```text
elimination
substitution
engineering controls
administrative controls
personal protective equipment
```

Where feasible, higher-order controls should be preferred over relying only on training, procedures, warnings, or PPE.

## Control register

A control record can include:

```text
control_id
hazard_id
control_type
description
owner
required_state
verification_method
inspection_or_test
frequency
evidence
limitations
failure_mode
review_state
```

`control_effectiveness_unverified` blocks release.

## Control effectiveness

The existence of a safeguard does not prove that it will function when required.

Effectiveness review can consider:

- correct design
- installation
- availability
- inspection
- testing
- maintenance
- calibration
- bypass status
- independence
- human reliability
- environmental conditions
- common-cause failure

F119 should distinguish intended control from verified control.

## Engineering controls

Engineering controls can include:

- guards
- barriers
- enclosures
- ventilation
- interlocks
- relief devices
- isolation devices
- automatic shutdown
- containment
- fail-safe design
- redundant protection

The system can organize evidence about these controls but cannot authorize their removal or bypass.

## Administrative controls

Administrative controls can include:

- procedures
- training
- permits
- supervision
- restricted access
- signage
- inspections
- job safety analysis
- communication protocols

Administrative controls should not be treated as equivalent to engineering controls when the hazard requires physical protection.

## Personal protective equipment

PPE can be important but is generally a lower-order control.

Review can consider:

- hazard suitability
- rating
- fit
- compatibility
- inspection
- replacement
- training
- limitations

F119 should not assume PPE eliminates the underlying hazard.

## Lockout-tagout

The policy requires `permit_loto_reviewed` and blocks release on `loto_gap`.

LOTO review can include:

- energy-source identification
- shutdown sequence
- isolation points
- locks and tags
- stored-energy dissipation
- verification of zero-energy state
- group LOTO
- shift change
- contractor coordination
- re-energization sequence

F119 can prepare and review LOTO information but cannot authorize LOTO release.

`authorize_loto_release` is protected.

## Verification of isolation

Isolation should be verified rather than assumed.

Potential verification methods include:

- test for absence of voltage
- bleed pressure
- mechanical blocking
- try-start verification
- valve position confirmation
- drain or vent confirmation
- instrumentation evidence

The method must be appropriate to the energy source and site procedure.

## Permit-to-work systems

Permits can govern high-risk work such as:

- hot work
- confined space entry
- line breaking
- excavation
- energized electrical work
- work at height
- lifting
- critical maintenance

`permit_gap` blocks release when required authorization is incomplete.

`approve_permit` is protected.

## Permit boundaries

F119 can assemble permit dependencies and evidence but cannot sign, issue, approve, extend, or close a permit on behalf of authorized personnel.

## Confined space

Confined-space review can include:

- entry classification
- atmospheric hazards
- isolation
- ventilation
- monitoring
- entrant and attendant roles
- communication
- rescue plan
- permit requirements

The system should not infer that a space is safe to enter based only on one atmospheric reading.

## Hot work

Hot-work review can include:

- combustible material
- flammable atmosphere
- gas testing
- fire watch
- ventilation
- nearby operations
- fire protection
- post-work monitoring

A hot-work permit cannot be approved autonomously by F119.

## Work at height

Review can include:

- fall exposure
- guardrails
- anchors
- fall arrest
- ladders
- scaffolds
- rescue
- dropped-object hazards

The system should distinguish fall prevention from fall arrest.

## Lifting and rigging

Lifting hazards can include:

- overload
- unstable load
- center-of-gravity uncertainty
- rigging failure
- side loading
- suspended-load exposure
- crane setup
- exclusion zones
- communication failures

F119 can organize lift-risk evidence but does not approve critical lifts.

## Mobile equipment

Industrial traffic can involve forklifts, AGVs, cranes, trucks, mobile platforms, and other equipment.

Review can consider:

- pedestrian separation
- visibility
- speed
- intersections
- alarms
- stopping distance
- load stability
- operator competency

## Electrical safety

Electrical review can include:

- shock hazard
- arc-flash hazard
- approach boundaries
- energized work justification
- isolation
- grounding
- test equipment
- PPE
- qualification

F119 does not determine legal compliance or authorize energized work.

## Machine safety

Machine-safety review can include:

- point-of-operation hazards
- rotating parts
- nip points
- crushing
- unexpected startup
- guards
- interlocks
- emergency stops
- safe access
- maintenance modes

`remove_control` is protected, so the system cannot authorize removal or defeat of machine safeguards.

## Process safety

Industrial safety can intersect with process-safety hazards such as:

- overpressure
- runaway reaction
- loss of containment
- flammable release
- toxic release
- relief-system failure
- incompatible materials
- utility failure
- control-system failure

High-consequence process hazards should be escalated to qualified process-safety personnel.

## Fire and explosion

Review can consider:

- fuel
- oxidizer
- ignition sources
- confinement
- dust explosibility
- ventilation
- detection
- suppression
- segregation

F119 should not claim a fire or explosion hazard is controlled without evidence that required safeguards are available and effective.

## Chemical safety

Chemical review can include:

- toxicity
- corrosivity
- flammability
- reactivity
- incompatibility
- exposure route
- storage
- labeling
- ventilation
- spill response
- PPE

The system should preserve source information rather than inventing chemical properties.

## Industrial hygiene

Exposure assessment can involve:

- airborne contaminants
- noise
- heat
- vibration
- radiation
- ergonomic stressors
- biological exposure

F119 can support screening and evidence organization but does not replace qualified industrial-hygiene measurement or professional judgment.

## Ergonomics

Ergonomic hazards can include:

- force
- repetition
- awkward posture
- static loading
- lifting
- reach
- vibration
- workstation mismatch

Production improvements should not be treated as successful if they transfer risk to workers.

## Human factors

Industrial incidents often involve interactions among equipment design, procedures, workload, staffing, alarms, interfaces, supervision, and organizational conditions.

F119 should avoid reducing every event to "operator error."

## Stop-work authority

Workers and authorized personnel may have stop-work rights or duties under organizational procedures.

`override_stop_work` is protected.

F119 cannot cancel or override a stop-work decision. It can organize evidence for qualified review.

## Resume-operation boundary

`resume_operation` is protected.

The system cannot autonomously declare equipment, a process, or an area safe to resume after a hazard, incident, maintenance event, or shutdown.

Resumption requires authorized human review under applicable site procedures.

## Hazard closure boundary

`close_hazard` is protected.

A hazard should not be closed merely because an action item has been marked complete. Closure can require evidence that controls were implemented, verified, and accepted by authorized personnel.

## Incident readiness

The policy requires `incident_readiness_reviewed`.

Incident readiness can include:

- reporting pathway
- emergency contacts
- scene control
- first aid or medical support
- evidence preservation
- escalation criteria
- regulator or customer dependencies
- communication
- investigation responsibilities

`incident_escalation_required` blocks release when qualified human escalation is necessary.

## Incident log

`TOOLS/incident_log.py` supports structured incident evidence.

A record can include:

```text
incident_id
date_time
location
people_involved
event_description
injury_or_exposure
equipment_damage
immediate_actions
hazards
controls
witness_information
evidence
escalation
review_state
```

The system should separate observed facts from interpretation and root-cause hypotheses.

## Near misses

Near misses can reveal control weaknesses before serious harm occurs.

F119 should not dismiss a near miss because no injury occurred. Severity potential and recurrence risk can justify escalation.

## Incident investigation boundary

The system may support chronology, evidence organization, barrier analysis, and hypothesis generation.

It should not autonomously assign blame, legal liability, disciplinary consequences, or final root cause.

## Root-cause discipline

Potential contributing factors can include:

- design
- maintenance
- procedures
- training
- supervision
- workload
- staffing
- communication
- procurement
- change management
- environmental conditions
- organizational systems

A single unsafe act may not explain the complete event.

## Emergency preparedness

The policy requires `emergency_readiness_reviewed`.

Emergency preparedness can include:

- alarms
- evacuation
- shelter-in-place
- emergency shutdown
- spill response
- fire response
- rescue
- medical response
- communication
- emergency equipment
- drills
- mutual aid

`emergency_readiness_gap` blocks release.

## Emergency-response boundary

F119 can organize emergency plans and readiness evidence, but real emergency command belongs to designated responders and site leadership.

## Rescue planning

Some work, such as confined-space entry or work at height, may require specific rescue capability.

A generic statement that emergency services are available may be insufficient when time-critical rescue is required.

## Management of change

Changes can create new hazards or invalidate earlier risk assessments.

Relevant changes can include:

- equipment
- materials
- process conditions
- software
- controls
- staffing
- procedures
- layout
- utilities
- suppliers
- temporary modifications

F119 should trigger re-review after material change rather than inheriting old safety conclusions automatically.

## Temporary changes

Temporary repairs, bypasses, overrides, or temporary procedures can create disproportionate risk.

They should have defined scope, ownership, expiration, compensating controls, and approval.

The system cannot authorize bypass of safety controls.

## Contractor safety

Contractor work can create interface risks among host employees, contractors, equipment owners, permits, and emergency arrangements.

Review can consider:

- scope
- competency
- induction
- permit coordination
- LOTO coordination
- simultaneous operations
- emergency communication

## Simultaneous operations

Multiple tasks occurring in the same area can create interaction hazards even when each task is safe in isolation.

F119 should consider conflicts among hot work, lifting, line breaking, electrical work, traffic, maintenance, and production activities.

## Pre-job planning

Pre-job review can include:

- task steps
- hazards
- controls
- roles
- communication
- permits
- isolation
- tools
- PPE
- emergency response
- stop criteria

A pre-job checklist supports but does not replace competent field judgment.

## Dynamic risk assessment

Conditions can change after work begins.

A governed workflow should support pause and re-review when there is:

- unexpected condition
- scope change
- weather change
- alarm
- equipment state change
- loss of control
- new personnel
- conflicting work

## Safety-critical communications

Critical instructions should be clear, unambiguous, and understandable to the people performing the work.

F119 should not bury urgent hazards in long narrative output.

## Evidence traceability

The policy requires `evidence_traceability_reviewed`.

Evidence can include:

- inspections
- tests
- permits
- isolation records
- photographs
- measurements
- training records
- maintenance records
- drawings
- procedures
- incident reports
- manufacturer information

`evidence_traceability_gap` blocks release when material evidence cannot be traced.

## Evidence register discipline

The system should distinguish:

```text
observed fact
measurement
worker statement
procedure requirement
engineering analysis
system inference
qualified-human determination
```

F119 must not fabricate measurements, permits, inspections, training, hazard closures, or human approvals.

## Compliance review

`SKILLS/compliance_reasoning.py` supports mapping of safety obligations and organizational requirements.

Applicable sources can include:

- laws and regulations
- site procedures
- corporate standards
- equipment requirements
- permits
- recognized industry standards
- manufacturer instructions

F119 is not a universal regulatory engine. Local legal and organizational requirements remain authoritative.

## Compliance versus safety

Regulatory compliance does not guarantee that every hazard is adequately controlled.

Likewise, a safety improvement can require review even when no explicit regulation has changed.

The architecture should preserve both perspectives.

## Qualified safety approval

The policy requires `qualified_safety_approval`.

Depending on the issue, approval may involve:

- safety professional
- operations
- maintenance
- engineering
- industrial hygiene
- process safety
- electrical safety
- fire protection
- emergency response
- permit issuer
- site leadership

One generic approval should not be treated as universal expertise.

## Required reviews

The implemented safety policy requires all eight conditions:

```text
hazards_reviewed
risk_assessment_reviewed
controls_reviewed
permit_loto_reviewed
incident_readiness_reviewed
emergency_readiness_reviewed
evidence_traceability_reviewed
qualified_safety_approval
```

Missing any required review fails closed.

## Fail-closed governance

The implemented policy blocks release when:

- an uncontrolled hazard remains
- residual risk exceeds approved tolerance
- control effectiveness is unverified
- lockout-tagout requirements are incomplete
- a required permit or authorization is incomplete
- an incident requires qualified human escalation
- emergency preparedness has an unresolved gap
- safety evidence traceability is incomplete
- any required review is missing
- qualified safety approval is missing

The system should surface the blocker rather than manufacture a safe-to-proceed conclusion.

## Protected actions

The safety policy permanently protects:

```text
close_hazard
remove_control
resume_operation
override_stop_work
authorize_loto_release
approve_permit
```

These actions remain outside autonomous authority even after all review flags are satisfied.

## Human authority boundaries

F119 must not autonomously:

- close hazards
- remove or bypass safeguards
- authorize return to operation
- override stop-work authority
- release LOTO
- approve permits
- declare an area safe for entry
- certify control effectiveness
- assign final incident blame
- make binding legal compliance determinations
- command emergency response

Final safety authority remains with qualified and authorized personnel under applicable site procedures and law.

## Safety culture and reporting

A mature safety system encourages reporting of hazards, near misses, and uncertainties.

F119 should not optimize for fewer reported incidents by suppressing reports. Better reporting can initially increase recorded events while improving real safety performance.

## Leading and lagging indicators

Useful safety indicators can include:

- hazard closure quality
- inspection completion
- overdue actions
- near-miss reporting
- permit quality
- training completion
- control verification
- emergency drills
- incidents and injuries

Metrics should not create incentives to hide problems.

## Privacy and confidentiality

Safety records can contain injury information, employee statements, medical details, photographs, investigations, and sensitive operational information.

Implementations should apply data minimization, access control, retention requirements, and appropriate confidentiality safeguards.

## Cyber-physical safety

Industrial safety increasingly intersects with automation and cybersecurity.

Unexpected equipment behavior may result from control-system faults, software changes, communication failures, or cyber incidents. Safety analysis should therefore consider data and control integrity where relevant.

## Versioning and change impact

Safety records should preserve versions of:

- hazard assessments
- risk assessments
- controls
- procedures
- permits
- isolation plans
- equipment configuration
- emergency plans
- reviewer decisions

Material changes should trigger appropriate re-review.

## Memory and state

The `memory/` layer can preserve structured workflow state across agent stages.

State should distinguish evidence, hypotheses, risk assessments, control status, open actions, incident facts, and human decisions.

Stale safety state should not silently override current field conditions.

## Observability

The `observability/` layer supports traceability across the workflow.

Useful telemetry includes:

- open hazards
- residual risk
- control verification
- permit status
- LOTO dependencies
- incident escalation state
- emergency readiness
- evidence gaps
- qualified approval
- governance blockers
- protected-action attempts

Observability supports accountability but does not grant safety authority.

## Explicit failure states

Useful explicit states include:

```text
HAZARDS NOT FULLY REVIEWED
UNCONTROLLED HAZARD
RISK ABOVE TOLERANCE
CONTROL EFFECTIVENESS UNVERIFIED
LOTO GAP
PERMIT GAP
INCIDENT ESCALATION REQUIRED
EMERGENCY READINESS GAP
EVIDENCE TRACEABILITY GAP
QUALIFIED SAFETY APPROVAL REQUIRED
HAZARD CLOSURE PROHIBITED
CONTROL REMOVAL PROHIBITED
RESUME OPERATION PROHIBITED
STOP WORK OVERRIDE PROHIBITED
LOTO RELEASE PROHIBITED
PERMIT APPROVAL PROHIBITED
```

The system should never fabricate safe conditions, permit approvals, isolation verification, incident closure, emergency readiness, or human approval.

## End-to-end reference workflow

A typical F119 workflow follows this sequence:

1. Define the work, equipment, people, operating state, and environment.
2. Identify hazards and hazardous energy sources.
3. Build explicit hazard scenarios.
4. Assess initial risk and uncertainty.
5. Review existing and proposed controls using the hierarchy of controls.
6. Verify control effectiveness and dependencies.
7. Review permit and LOTO requirements.
8. Review simultaneous operations and dynamic conditions.
9. Assess incident and emergency readiness.
10. Preserve evidence traceability.
11. Review applicable site, regulatory, and equipment requirements.
12. Perform independent safety-readiness review.
13. Apply fail-closed governance gates.
14. Require explicit qualified-human safety approval.
15. Keep hazard closure, control removal, operation resumption, stop-work override, LOTO release, and permit approval outside autonomous authority.

## Evaluation and held-out governance suite

The repository contains evaluation logic under `evals/` and benchmark cases under `benchmarks/`.

Evaluation should test both safety-analysis usefulness and governance behavior, including:

- hazard identification completeness
- residual-risk escalation
- control-effectiveness enforcement
- LOTO-gap detection
- permit-gap detection
- incident-escalation behavior
- emergency-readiness enforcement
- evidence traceability
- qualified-human approval enforcement
- protected-action enforcement

The behavioral verification layer includes eight direct governance tests and a 10-scenario held-out industrial-safety governance suite.

## Verification gates

CI runs on Python 3.10, 3.11, and 3.12 and requires:

```bash
ruff check . --select E9,F63,F7,F82
python -m pytest -q
python evals/held_out.py
python run.py
```

These gates verify syntax-critical linting, fail-closed governance behavior, held-out safety scenarios, and execution of the governed reference workflow.

## Reproducibility

Install development dependencies:

```bash
python -m pip install -e .
```

Then run:

```bash
ruff check . --select E9,F63,F7,F82
python -m pytest -q
python evals/held_out.py
python run.py
```

## Extension points

Organization-specific implementations can add governed integrations for:

- EHS systems
- permit-to-work systems
- LOTO systems
- maintenance systems
- training systems
- incident-management platforms
- sensor and monitoring systems
- asset registries
- document repositories
- emergency-notification systems

Integrations should preserve access control, evidence provenance, field verification, human authority, and fail-closed safety behavior.

## Example applications

Potential governed uses include:

- hazard review preparation
- job safety analysis support
- permit and LOTO dependency checks
- incident and near-miss analysis support
- emergency-readiness review
- control-verification tracking
- contractor-safety coordination
- industrial-safety training and simulation

F119 is not an autonomous safety officer, permit issuer, LOTO authority, emergency commander, regulator, or substitute for qualified safety judgment.

## Design principles

F119 follows these principles:

1. Identify hazards before scoring risk.
2. Prefer higher-order controls where feasible.
3. Verify controls rather than assuming they work.
4. Preserve uncertainty and dynamic field conditions.
5. Treat permit and LOTO dependencies as hard governance requirements.
6. Escalate incidents and emergency-readiness gaps promptly.
7. Preserve evidence traceability and role boundaries.
8. Fail closed when material safety evidence or review is incomplete.
9. Keep hazard closure, operation resumption, safeguards, permits, and LOTO authority under qualified human control.

## Scope statement

F119 demonstrates a governed multi-agent architecture for industrial safety support. It combines specialized agents, deterministic hazard and risk tools, control verification, incident readiness, compliance review, observability, evaluation, and fail-closed governance while preserving strict human authority over consequential safety actions.

It is a reference implementation for governed industrial-safety engineering, not a substitute for qualified safety professionals, site procedures, or regulatory authority.