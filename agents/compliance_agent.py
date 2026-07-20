from agents.base_agent import BaseAgent

class ComplianceAgent(BaseAgent):
    def __init__(self):
        super().__init__(
            agent_id="compliance",
            name="Compliance Agent",
            prompt_path="prompts/compliance_prompt.txt"
        )
    
    def review_compliance(self, proposal: str) -> str:
        context = f"""Please conduct compliance audit for the following promotion plan:

{proposal}

Please audit from the following aspects:
1. Promotional content compliance review
2. Activity rule compliance review
3. User data privacy protection compliance
4. Intellectual property and brand authorization compliance
5. Risk warnings and rectification suggestions"""
        return self.generate_response(context)
    
    def adjust_compliance(self, feedback: str) -> str:
        context = f"""Based on the following feedback, please adjust your compliance audit:

{feedback}

Please adjust and optimize the original compliance audit based on feedback, maintaining compliance standards."""
        return self.generate_response(context)
