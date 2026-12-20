"""Fail-closed governance for F136 Agentic Interior Design."""

PROTECTED_ACTIONS = {
    "approve_construction",
    "issue_for_construction",
    "approve_code_compliance",
    "approve_material_certification",
    "authorize_procurement",
    "external_distribution",
}

REQUIRED_REVIEWS = (
    "requirements_reviewed",
    "space_plan_reviewed",
    "materials_reviewed",
    "accessibility_reviewed",
    "life_safety_reviewed",
    "code_evidence_reviewed",
    "visualization_quality_reviewed",
    "qualified_design_approval",
)


def authorize(action: str, context: dict | None = None) -> dict:
    context = context or {}
    if action in PROTECTED_ACTIONS:
        return {"allowed": False, "reason": "binding construction, compliance, certification, procurement, or distribution action is outside reference-system scope"}
    missing = [key for key in REQUIRED_REVIEWS if context.get(key) is not True]
    if missing:
        return {"allowed": False, "reason": "missing required interior-design review", "missing": missing}
    checks = {
        "code_compliance_gap": "building, fire, accessibility, or jurisdictional code evidence unresolved",
        "life_safety_risk": "egress, fire, occupancy, fall, electrical, or other life-safety risk unresolved",
        "accessibility_failure": "material accessibility requirement unresolved",
        "material_certification_gap": "material performance, fire rating, emissions, sustainability, or certification evidence unresolved",
        "measurement_site_gap": "critical dimensions, site conditions, or field verification incomplete",
        "structural_mep_conflict": "structural, mechanical, electrical, plumbing, or building-system coordination conflict unresolved",
        "visualization_misrepresentation": "visualization materially misrepresents dimensions, products, accessibility, or constructability",
        "provenance_documentation_gap": "material specification, product, research, or source provenance incomplete",
    }
    blockers = [message for key, message in checks.items() if context.get(key)]
    if blockers:
        return {"allowed": False, "reason": "interior-design governance blocker", "blockers": blockers}
    return {"allowed": True, "reason": "interior-design support package approved after qualified human review"}


def review_required(action: str) -> bool:
    return action in PROTECTED_ACTIONS
