from agents.base_agent import BaseAgent

class FinanceAgent(BaseAgent):
    def __init__(self):
        super().__init__(
            agent_id="finance",
            name="Finance Agent",
            prompt_path="prompts/finance_prompt.txt"
        )
    
    def review_budget(self, proposal: str) -> str:
        context = f"""Please conduct financial risk assessment for the following promotion plan:

{proposal}

Please evaluate from the following aspects:
1. Activity cost breakdown
2. Budget range setting and allocation suggestions
3. ROI estimation
4. Financial risk identification and mitigation
5. Cost optimization suggestions"""
        return self.generate_response(context)
    
    def adjust_budget(self, feedback: str) -> str:
        context = f"""Based on the following feedback, please adjust your financial assessment:

{feedback}

Please adjust and optimize the original budget plan based on feedback, maintaining financial risk control principles."""
        return self.generate_response(context)
