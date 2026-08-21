from AGENTS import requirements_agent,space_agent,materials_agent,visualization_agent,review_agent
def run(c): return {'requirements':requirements_agent.run(c),'space':space_agent.run(c),'materials':materials_agent.run(c),'visualization':visualization_agent.run(c),'review':review_agent.run(c)}
