from agents.base_agent import BaseAgent

class MarketAgent(BaseAgent):
    def __init__(self):
        super().__init__(
            agent_id="market",
            name="Marketing Agent",
            prompt_path="prompts/market_prompt.txt"
        )
    
    def propose_campaign(self, initial_context: str = "") -> str:
        context = f"""Please plan an online promotion campaign for '{initial_context}'.
Please propose your creative plan from the following aspects:
1. Campaign theme and creative concept
2. Communication channel strategy
3. Activity process design
4. User interaction and viral mechanics
5. KOL/influencer collaboration strategy"""
        return self.generate_response(context)
    
    def refine_proposal(self, feedback: str) -> str:
        context = f"""Based on the following feedback, please optimize your promotion plan:

{feedback}

Please supplement and optimize the original plan based on feedback, without changing the core creative direction."""
        return self.generate_response(context)
