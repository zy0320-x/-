from agents.base_agent import BaseAgent

class HostAgent(BaseAgent):
    def __init__(self):
        super().__init__(
            agent_id="host",
            name="Host Agent",
            prompt_path="prompts/host_prompt.txt"
        )
    
    def start_meeting(self, topic: str) -> str:
        context = f"""Meeting started! Today's discussion topic: {topic}

Please introduce meeting rules, then guide the first speaker to begin."""
        return self.generate_response(context)
    
    def guide_next_speaker(self, previous_speech: str, current_speaker: str) -> str:
        context = f"""Previous speaker's content:

{previous_speech}

Next, please guide {current_speaker} to speak. Briefly summarize the previous round's viewpoints and ask targeted questions to guide deeper discussion."""
        return self.generate_response(context)
    
    def check_convergence(self, discussion_summary: str) -> str:
        context = f"""Summary of current discussion:

{discussion_summary}

Please judge whether Marketing, Finance, and Compliance have reached consensus. If consensus is reached, summarize the final plan and announce meeting adjournment. If not, identify divergences and guide the next round of discussion."""
        return self.generate_response(context)
    
    def stop_discussion(self, reason: str) -> str:
        context = f"""Discussion needs to be terminated. Reason: {reason}

Please formally announce meeting adjournment and summarize meeting outcomes."""
        return self.generate_response(context)
    
    def summarize(self, full_log: str) -> str:
        context = f"""Meeting has ended. Please generate a meeting summary based on the following dialogue log:

{full_log}

Summary should include:
1. Initial views of all parties
2. Discussion controversies
3. Final consensus
4. Implementation optimizations"""
        return self.generate_response(context)
