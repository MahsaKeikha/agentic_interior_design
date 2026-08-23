from AGENTS import materials_agent, requirements_agent, review_agent, space_agent, visualization_agent
from safety.policy import authorize


def run(case: dict) -> dict:
    result = {
        "requirements": requirements_agent.run(case),
        "space": space_agent.run(case),
        "materials": materials_agent.run(case),
        "visualization": visualization_agent.run(case),
        "review": review_agent.run(case),
    }
    governance = authorize("release_support_package", case.get("governance", {}))
    result["governance"] = governance
    result["released"] = governance["allowed"]
    return result
