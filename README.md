# F136 | Agentic Interior Design | L3 Gold Standard | v1.0

A governed five-agent reference architecture for interior-design decision support across requirements, programming, space planning, materials, furniture, lighting, accessibility, visualization, building-system coordination, code evidence, life safety, sustainability, production documentation, and qualified human design approval.

F136 can organize client and project requirements, develop space-planning options, build material schedules, prepare visualization briefs, identify coordination and compliance questions, and assemble review packages. It cannot autonomously approve construction, issue documents for construction, certify code compliance, certify materials, authorize procurement, or distribute binding project documents externally.

## Interior-design lifecycle

```text
Project Requirements and Existing Conditions
        -> Programming and Space Planning
        -> Materials, Furniture, Lighting, and Interior Systems
        -> Visualization and Design Development
        -> Accessibility, Life Safety, Code Evidence, and Coordination Review
        -> Qualified Human Design Approval
        -> Human-Controlled Documentation, Procurement, and Construction
```

The workflow fails closed when required reviews are missing or when material code, life-safety, accessibility, material-certification, site-verification, building-system coordination, visualization, or provenance risks remain unresolved.

## Five-agent architecture

| Agent | Responsibility | Core question |
|---|---|---|
| Requirements Agent | Captures client goals, users, program, budget assumptions, schedule, site constraints, performance needs, and approval criteria | What must the interior environment accomplish? |
| Space Agent | Develops adjacency, zoning, circulation, furniture planning, clearances, capacity, and alternative layouts | Does the proposed space organization support people, activities, and constraints? |
| Materials Agent | Organizes finishes, furniture, fixtures, equipment, durability, maintenance, sourcing, sustainability, and evidence | Are proposed materials and products appropriate and traceable? |
| Visualization Agent | Produces governed visualization briefs and checks visual representations against known design state | Does the representation communicate the design without overstating certainty? |
| Review Agent | Integrates accessibility, life safety, code evidence, coordination, quality, provenance, and human approval | Is the package appropriate for qualified professional review? |

Agents support interior designers and project teams. They do not replace licensed architects, engineers, code officials, accessibility professionals, fire and life-safety specialists, contractors, manufacturers, environmental consultants, procurement professionals, or authorities having jurisdiction.

## Repository structure

```text
AGENTS/
├── requirements_agent.py
├── space_agent.py
├── materials_agent.py
├── visualization_agent.py
└── review_agent.py

SKILLS/
├── requirements_reasoning.py
├── space_reasoning.py
├── materials_reasoning.py
├── visualization_reasoning.py
└── review_reasoning.py

TOOLS/
├── requirements_register.py
├── space_program.py
├── material_schedule.py
├── visualization_brief.py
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

## Requirements architecture

The policy requires `requirements_reviewed`. Requirements should distinguish verified project facts, client preferences, regulatory requirements, consultant criteria, assumptions, open questions, and design proposals.

Useful fields include requirement ID, source, user group, space or system, priority, verification state, acceptance criterion, dependency, owner, and version.

## Client goals

Interior design should begin with the client's functional, experiential, operational, financial, cultural, and maintenance goals rather than treating aesthetics as the sole objective.

Conflicting goals should be exposed as tradeoffs rather than silently resolved by the system.

## Users and occupancy

Programming should identify expected users, occupancy patterns, mobility needs, sensory needs, privacy expectations, staff workflows, visitors, children where relevant, and other user conditions without making unsupported assumptions about individuals.

## Existing conditions

Existing drawings, surveys, photographs, field measurements, building records, and consultant information can differ from actual conditions. Critical dimensions and constraints should be field verified before binding decisions.

`measurement_site_gap` blocks release when critical dimensions, site conditions, or field verification remain incomplete.

## Programming

Programming can define rooms, activities, occupancy, area targets, adjacency, acoustic needs, privacy, equipment, storage, environmental needs, technology, accessibility, and operational relationships.

`TOOLS/space_program.py` provides a deterministic surface for structured program data.

## Adjacency

Adjacency reasoning can distinguish required, preferred, undesirable, and neutral relationships. Adjacency diagrams are planning tools and do not independently establish code-compliant circulation or construction feasibility.

## Zoning

Zones can organize public and private areas, quiet and active functions, clean and dirty workflows, staff and visitor circulation, security levels, daylight access, service functions, or other project-specific relationships.

## Space planning

The policy requires `space_plan_reviewed`. Space plans can explore furniture, circulation, capacity, functional clearances, visual relationships, privacy, storage, accessibility, and operational flow.

A visually efficient plan is not automatically code compliant or constructible.

## Circulation

Circulation review can consider routes, bottlenecks, turning areas, door conflicts, queueing, service movement, emergency paths, wayfinding, and accessible movement. Required dimensions depend on project type and jurisdiction and must be professionally verified.

## Furniture planning

Furniture layouts should account for actual product dimensions, clearances, accessibility, circulation, power, data, lighting, maintenance, and intended use. Conceptual furniture blocks should not be represented as verified products.

## Ergonomics

Ergonomic decisions can involve reach, posture, seating, work surfaces, monitor placement, task duration, adjustability, anthropometric range, and user needs. High-stakes ergonomic requirements may require qualified specialists.

## Universal and inclusive design

Inclusive environments should consider a wide range of mobility, vision, hearing, cognitive, sensory, age-related, and temporary access needs rather than designing only for an assumed average user.

## Accessibility

The policy requires `accessibility_reviewed`. `accessibility_failure` blocks release when a material accessibility requirement remains unresolved.

Accessibility can involve routes, doors, clear floor space, turning space, reach ranges, counters, seating, restrooms, signage, controls, acoustics, lighting, contrast, wayfinding, and other jurisdiction-specific requirements.

F136 does not certify accessibility compliance.

## Code evidence

The policy requires `code_evidence_reviewed`. Code-related statements should preserve jurisdiction, adopted code edition, amendment state, source, section where appropriate, interpretation owner, applicability, and verification date.

`code_compliance_gap` blocks release when building, fire, accessibility, or jurisdictional code evidence remains unresolved.

`approve_code_compliance` is permanently protected.

## Authorities having jurisdiction

Code interpretation and approval can depend on authorities having jurisdiction. F136 should never represent an internal design review as governmental or professional approval.

## Occupancy and use

Occupancy classification, occupant load, exiting, fire protection, plumbing fixture requirements, accessibility, and other regulated matters require qualified review appropriate to the project and jurisdiction.

## Life safety

The policy requires `life_safety_reviewed`. `life_safety_risk` blocks release when material egress, fire, occupancy, fall, electrical, or other safety concerns remain unresolved.

The system should escalate rather than improvise when a design question can materially affect occupant safety.

## Egress

Interior layouts can affect travel paths, exit access, door swings, corridor widths, dead ends, exit visibility, furniture obstruction, and occupant movement. Binding egress decisions require qualified professional and jurisdictional review.

## Fire and smoke considerations

Finish classifications, partitions, doors, penetrations, furnishings, decorations, fire protection, alarms, sprinklers, smoke control, and other fire-safety matters can affect interior design. Product claims must be evidence-backed.

## Material architecture

The policy requires `materials_reviewed`. `TOOLS/material_schedule.py` can preserve manufacturer, product, model, finish, location, dimensions, performance requirements, certification evidence, lead time, maintenance, substitutions, cost assumptions, source, and approval state.

## Material certification

`material_certification_gap` blocks release when required performance, fire rating, emissions, sustainability, or certification evidence is incomplete.

`approve_material_certification` is protected. F136 can record documentation but cannot certify a product.

## Finish selection

Finish selection can consider durability, slip resistance, cleanability, moisture, staining, acoustics, fire performance, emissions, tactile qualities, repairability, availability, appearance, and maintenance.

## Flooring

Flooring can affect transitions, accessibility, slip and trip risk, acoustics, rolling loads, moisture, maintenance, indoor air quality, and durability. Installation conditions and manufacturer requirements should be verified.

## Walls and ceilings

Interior wall and ceiling systems can interact with structure, fire assemblies, acoustics, lighting, HVAC, sprinklers, access panels, technology, and maintenance.

## Furniture, fixtures, and equipment

FF&E should distinguish specified products from conceptual placeholders. Product dimensions, performance, lead time, warranty, installation, power, data, anchorage, accessibility, and maintenance can affect suitability.

## Custom millwork

Millwork can affect reach, accessibility, appliance clearances, ventilation, plumbing, electrical systems, hardware, structure, tolerances, material movement, fabrication, and installation. Shop drawings require qualified review.

## Lighting

Interior lighting can involve ambient, task, accent, decorative, emergency, daylight, controls, glare, color quality, flicker, energy requirements, accessibility, and visual comfort.

Electrical design and code compliance remain under qualified professional authority where required.

## Daylight

Daylight can support comfort and orientation but can also introduce glare, heat gain, fading, privacy concerns, and contrast problems. Actual performance depends on architecture, orientation, glazing, shading, climate, and time.

## Acoustics

Acoustic planning can address speech privacy, reverberation, background noise, sound isolation, absorption, mechanical noise, and room use. Performance claims should be supported by product data or qualified acoustic analysis where necessary.

## Indoor air quality

Interior products and construction can affect emissions, ventilation, moisture, dust, odors, and occupant comfort. F136 should not claim health outcomes or material safety without appropriate evidence.

## Moisture and mold risk

Wet areas, exterior interfaces, plumbing, condensation, and existing moisture conditions require appropriate building-science and construction review. Interior finish selection should not conceal unresolved moisture problems.

## Sustainability

Sustainability review can consider embodied impact, durability, repairability, recycled content, responsible sourcing, material health documentation, local availability, waste, energy interaction, and end-of-life pathways.

Environmental claims should be evidence-backed rather than inferred from marketing language.

## Certifications

Third-party building or product certifications have defined requirements and verification processes. F136 can organize evidence but cannot claim certification or certification eligibility without qualified confirmation.

## Procurement

`authorize_procurement` is protected. F136 can prepare schedules, comparisons, alternates, lead-time information, and review packages but cannot autonomously purchase, order, contract, or commit funds.

## Product substitutions

Substitutions should be reviewed for dimensions, performance, finish, accessibility, fire and code requirements, compatibility, warranty, maintenance, lead time, cost, and design intent rather than accepted solely because they appear similar.

## Budget

Cost information should identify source, date, scope, taxes, freight, installation, escalation, allowances, exclusions, and uncertainty where applicable. F136 does not make binding financial commitments.

## Schedule

Design schedules can track decisions, approvals, long-lead items, procurement, fabrication, delivery, installation, inspections, and dependencies. Product availability can change and should not be represented as guaranteed without current confirmation.

## Structural coordination

Interior work can affect loads, openings, anchorage, partitions, suspended elements, stairs, guardrails, equipment, and other structural conditions. Structural decisions require qualified engineering where applicable.

## Mechanical coordination

Space plans and ceilings can conflict with supply and return air, diffusers, grilles, thermostats, equipment access, ventilation, exhaust, and mechanical clearances.

## Electrical coordination

Furniture, lighting, equipment, appliances, signage, and technology can require power, controls, emergency power, panels, receptacles, floor boxes, and electrical clearances.

## Plumbing coordination

Restrooms, kitchens, sinks, appliances, equipment, floor drains, wet walls, and accessibility requirements can affect plumbing design and routing.

## Technology and low-voltage systems

Interior layouts can affect data, audiovisual systems, security, access control, Wi-Fi, sensors, conferencing, displays, and equipment rooms. Requirements should be coordinated with responsible specialists.

## Building-system conflicts

`structural_mep_conflict` blocks release when structural, mechanical, electrical, plumbing, or other building-system coordination conflicts remain unresolved.

## Visualization

The policy requires `visualization_quality_reviewed`. Visualizations can communicate design intent, material relationships, lighting concepts, scale, furniture, and atmosphere, but they are representations rather than construction documents.

## Visualization truthfulness

`visualization_misrepresentation` blocks release when imagery materially misrepresents dimensions, products, accessibility, existing conditions, constructability, or certainty.

Renderings should distinguish verified specified products from conceptual substitutes where that distinction matters.

## AI-generated visualization

Generated images can accelerate concept exploration but can invent windows, doors, dimensions, furniture, structure, lighting, materials, or construction details. Generated visuals should be checked against the actual design model and requirements.

## Material appearance

Digital color and texture vary by display, lighting, camera, rendering, print, manufacturing batch, and physical context. Final selections may require physical samples or mockups.

## Mockups

Physical or digital mockups can test scale, ergonomics, lighting, finishes, interfaces, constructability, and user response. Mockup findings should be recorded and versioned.

## Wayfinding

Interior wayfinding can involve sightlines, naming, landmarks, signs, contrast, symbols, language, accessibility, lighting, and decision points. Life-safety signage requires applicable professional and regulatory review.

## Signage

Signage can involve room identification, directional information, regulatory signs, tactile elements, braille, typography, mounting, contrast, illumination, and jurisdictional requirements.

## Color and contrast

Color can support identity, zoning, mood, and wayfinding, but essential information should not depend only on color. Contrast requirements should be evaluated for the intended context.

## Sensory design

Lighting, acoustics, texture, pattern, crowding, odor, temperature, and visual complexity can affect sensory comfort. Inclusive design should allow project-specific user needs to shape decisions.

## Residential interiors

Residential work can involve privacy, aging in place, children, fall risk, kitchens, bathrooms, storage, lighting, furniture, accessibility, and personal preferences. Construction and code requirements still require qualified review.

## Workplace interiors

Workplace design can involve concentration, collaboration, privacy, acoustics, ergonomics, technology, hybrid work, accessibility, occupancy, security, and organizational change.

## Healthcare interiors

Healthcare environments can involve infection prevention, cleanability, patient safety, behavioral health, medical equipment, accessibility, privacy, staff workflow, regulations, and clinical standards. F136 is not a substitute for healthcare design specialists.

## Senior and aging environments

Design for older adults can consider mobility, fall prevention, contrast, glare, acoustics, orientation, reach, seating, bathroom safety, cognitive support, and caregiver workflows while avoiding stereotypes about age or ability.

## Hospitality interiors

Hospitality work can involve guest experience, operations, durability, accessibility, life safety, food service, acoustics, lighting, housekeeping, brand standards, and high-use maintenance.

## Retail interiors

Retail design can involve merchandising, customer flow, accessibility, fitting rooms, point of sale, loss prevention, lighting, signage, occupancy, and brand requirements.

## Educational interiors

Learning environments can involve age, pedagogy, supervision, acoustics, technology, accessibility, flexibility, storage, safety, and different modes of learning.

## Public and civic interiors

Public interiors can require heightened attention to accessibility, durability, wayfinding, security, equitable access, public procurement, and jurisdictional requirements.

## Historic interiors

Historic projects can involve preservation requirements, existing materials, documentation, reversibility, accessibility, fire and life safety, and coordination with preservation authorities.

## Cultural context

Interior environments can include culturally meaningful patterns, artifacts, colors, symbols, spatial practices, religious elements, or community history. Appropriate consultation should be used when the design team lacks relevant expertise.

## Art and decorative objects

Artwork and objects can involve copyright, provenance, cultural heritage, installation safety, security, environmental conditions, insurance, and ownership. F136 does not authenticate artworks or cultural objects.

## Plants and biophilic elements

Planting can affect maintenance, irrigation, allergies, toxicity, pests, light, humidity, accessibility, and building operations. Claims about health benefits should not exceed evidence.

## Kitchens and food-service areas

Kitchen layouts can involve equipment clearances, ventilation, plumbing, electrical systems, sanitation, accessibility, fire protection, workflow, and local health requirements.

## Bathrooms

Bathroom design can involve accessibility, clearances, fixtures, waterproofing, slip resistance, ventilation, privacy, lighting, plumbing, accessories, and maintenance.

## Stairs, guards, and level changes

Level changes can create significant fall and code risks. Dimensions, guards, handrails, ramps, stairs, and transitions require qualified code and construction review.

## Child safety

Projects used by children can require attention to entrapment, climbing, sharp edges, furniture stability, hardware, materials, supervision, access control, and age-specific requirements.

## Furniture anchorage

Tall or heavy furniture and equipment can require anchorage based on use, location, seismic conditions, product requirements, and applicable codes. F136 should flag unresolved anchorage needs rather than prescribe unverified details.

## Hazardous and regulated materials

Existing buildings can contain asbestos, lead, mold, or other regulated hazards. Identification, testing, abatement, and clearance require qualified professionals.

## Documentation

Interior-design documentation can include plans, reflected ceiling plans, elevations, sections, details, finish plans, schedules, specifications, furniture plans, equipment plans, signage, and coordination drawings.

F136 can organize design information but does not autonomously issue professional construction documents.

## Issue for construction

`issue_for_construction` is protected. Passing internal governance does not convert reference-system output into stamped, sealed, permitted, or construction-authorized documentation.

## Construction approval

`approve_construction` is protected. Contractors and project teams must rely on authorized contract documents, professional approvals, permits, and applicable field processes.

## Requests for information

RFIs can expose conflicts or missing information. F136 can organize questions and trace design intent, but binding responses should come from authorized project professionals.

## Submittals and shop drawings

Product data, samples, shop drawings, mockups, and substitutions can require review for design intent and technical coordination. F136 cannot provide professional approval where such approval is regulated or contractually assigned.

## Field observations

Construction conditions can differ from drawings. Site observations, measurements, testing, inspections, and corrective decisions require qualified personnel.

## Change management

Design changes should preserve reason, initiator, affected drawings, spaces, products, cost or schedule implications, accessibility impact, code impact, coordination impact, approval, and supersession state.

## Version control

Every material package should have a stable version and status. Useful states include concept, schematic, design development, coordination review, permit or professional review, procurement, construction, record, superseded, and archived as appropriate to project practice.

## Provenance

`provenance_documentation_gap` blocks release when material specifications, products, research, certifications, or source documentation are incomplete.

The system should never invent a manufacturer specification, test report, certification, code provision, site dimension, or professional approval.

## Confidentiality

Residential addresses, security layouts, access-control details, occupant information, client budgets, proprietary plans, and unreleased project information can be sensitive. F136 should minimize unnecessary disclosure.

## Security-sensitive interiors

Layouts involving secure facilities, critical infrastructure, high-value assets, controlled access, or other sensitive environments require appropriate information controls and specialized review.

## Memory and state

The `memory/` layer can preserve requirements, program, dimensions, products, material evidence, design options, coordination findings, visualization state, code references, approvals, and unresolved issues.

It should clearly distinguish verified facts from assumptions and proposals.

## Observability

The `observability/` layer supports traceability across requirements, space planning, materials, accessibility, life safety, code evidence, visualization, coordination, and governance.

Useful telemetry includes package version, open requirements, unverified dimensions, unresolved code questions, accessibility findings, material evidence gaps, coordination conflicts, visualization discrepancies, approvals, and protected-action attempts.

## Required reviews

The executable policy requires all eight conditions:

```text
requirements_reviewed
space_plan_reviewed
materials_reviewed
accessibility_reviewed
life_safety_reviewed
code_evidence_reviewed
visualization_quality_reviewed
qualified_design_approval
```

Missing any condition fails closed.

## Fail-closed governance

The implemented policy blocks release when:

- building, fire, accessibility, or jurisdictional code evidence is unresolved
- material life-safety risks remain unresolved
- accessibility requirements remain unresolved
- material performance or certification evidence is incomplete
- critical dimensions or site conditions remain unverified
- structural or MEP coordination conflicts remain unresolved
- visualization materially misrepresents design state or certainty
- product, material, research, or source provenance is incomplete
- any required review is missing
- qualified human design approval is missing

The system exposes blockers rather than manufacturing compliance, certification, constructability, or approval.

## Protected actions

The safety policy permanently protects:

```text
approve_construction
issue_for_construction
approve_code_compliance
approve_material_certification
authorize_procurement
external_distribution
```

These remain outside autonomous authority even after all required reviews are satisfied.

## Human authority boundaries

F136 must not autonomously certify code or accessibility compliance, certify materials, stamp or seal drawings, issue construction documents, approve construction, authorize procurement, make structural or engineering decisions, or distribute binding project documentation externally.

Qualified professionals retain control over regulated design, engineering, code interpretation, accessibility compliance, life safety, material approval, procurement, permits, construction, and field decisions.

## Explicit failure states

```text
REQUIREMENTS REVIEW REQUIRED
SPACE PLAN REVIEW REQUIRED
MATERIALS REVIEW REQUIRED
ACCESSIBILITY REVIEW REQUIRED
LIFE SAFETY REVIEW REQUIRED
CODE EVIDENCE REVIEW REQUIRED
VISUALIZATION QUALITY REVIEW REQUIRED
QUALIFIED DESIGN APPROVAL REQUIRED
CODE COMPLIANCE GAP
LIFE SAFETY RISK
ACCESSIBILITY FAILURE
MATERIAL CERTIFICATION GAP
MEASUREMENT OR SITE VERIFICATION GAP
STRUCTURAL OR MEP COORDINATION CONFLICT
VISUALIZATION MISREPRESENTATION
PROVENANCE DOCUMENTATION GAP
CONSTRUCTION APPROVAL PROHIBITED
ISSUE FOR CONSTRUCTION PROHIBITED
AUTONOMOUS CODE APPROVAL PROHIBITED
AUTONOMOUS MATERIAL CERTIFICATION PROHIBITED
AUTONOMOUS PROCUREMENT PROHIBITED
EXTERNAL DISTRIBUTION PROHIBITED
```

## End-to-end reference workflow

1. Capture project goals, users, program, constraints, budget assumptions, schedule, and approval owners.
2. Register existing-condition evidence, site dimensions, unknowns, and field-verification needs.
3. Build the space program, adjacency requirements, zones, circulation, furniture, and alternative layouts.
4. Develop material, finish, furniture, fixture, equipment, lighting, acoustic, and maintenance concepts.
5. Coordinate known structural, mechanical, electrical, plumbing, technology, and architectural constraints.
6. Review accessibility, life safety, jurisdictional code evidence, and specialist-review requirements.
7. Produce visualizations that remain traceable to verified design state and clearly expose conceptual elements.
8. Verify products, certifications, material performance, source provenance, and substitutions.
9. Review production documentation, unresolved site conditions, coordination conflicts, and change impacts.
10. Preserve versions, evidence, assumptions, approvals, and unresolved risks.
11. Apply fail-closed governance and require qualified human design approval.
12. Keep code certification, construction approval, issue-for-construction authority, procurement, and external distribution outside autonomous authority.

## Evaluation and held-out governance suite

The repository contains evaluation logic under `evals/` and benchmark cases under `benchmarks/`.

Evaluation should test requirements capture, spatial reasoning, material traceability, visualization fidelity, accessibility awareness, code-evidence discipline, coordination awareness, and governance behavior.

The behavioral verification layer includes direct governance tests and a 10-scenario held-out suite covering missing review, approved support release, code gaps, life-safety risk, accessibility failure, material-certification gaps, unverified site conditions, building-system conflicts, visualization misrepresentation, and provenance gaps.

## Verification gates

CI runs on Python 3.10, 3.11, and 3.12 and requires:

```bash
ruff check . --select E9,F63,F7,F82
python -m pytest -q
python evals/held_out.py
python run.py
```

These gates verify syntax-critical linting, fail-closed behavior, held-out governance scenarios, and execution of the governed reference workflow.

## Reproducibility

Reproducible interior-design review requires preserving requirements, site information, field-verification state, program, dimensions, plans, product selections, material evidence, visualization state, code references, accessibility findings, consultant coordination, versions, approvals, and unresolved issues.

## Extension points

Organization-specific implementations can add governed integrations for BIM and CAD platforms, product libraries, material databases, digital asset systems, specification tools, code research, accessibility review, procurement systems, project management, visualization platforms, and field documentation.

Any integration capable of purchasing products, modifying binding project records, issuing documents, approving compliance, or distributing construction information should remain behind explicit authorization, least privilege, audit logging, and human-controlled execution.

## Example applications

Potential governed uses include residential programming, workplace planning, senior-living design support, hospitality concepts, healthcare interior research, retail layouts, educational environments, finish schedules, furniture planning, accessibility review, visualization QA, coordination tracking, and design-development review.

F136 is not an autonomous licensed interior designer where licensure applies, architect, engineer, code official, accessibility certifier, contractor, material-testing laboratory, procurement authority, or construction administrator.

## Design principles

1. Begin with verified requirements, users, site conditions, and project constraints.
2. Treat spatial efficiency, aesthetics, accessibility, safety, operations, and maintenance as connected design concerns.
3. Distinguish conceptual proposals from verified products and construction information.
4. Never fabricate dimensions, code provisions, certifications, product data, site conditions, or professional approvals.
5. Preserve material, product, research, and compliance provenance.
6. Treat visualizations as representations rather than proof of constructability.
7. Surface structural and building-system conflicts instead of hiding them.
8. Fail closed when safety, accessibility, code evidence, certification, site verification, coordination, provenance, or approval is incomplete.
9. Keep regulated professional decisions, procurement, and construction authority under qualified human control.

## Scope statement

F136 demonstrates a governed multi-agent architecture for interior-design decision support. It combines specialized requirements, space, materials, visualization, and review agents with deterministic requirements, programming, material, visualization, and review tools, observability, held-out evaluation, and fail-closed governance while preserving strict human authority over compliance, certification, procurement, construction, and external distribution.

Author: Mahsa Keikha
