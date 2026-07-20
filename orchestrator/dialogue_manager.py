import json
import os
from datetime import datetime
from agents.market_agent import MarketAgent
from agents.finance_agent import FinanceAgent
from agents.compliance_agent import ComplianceAgent
from agents.host_agent import HostAgent
from config.config import Config

class DialogueManager:
    def __init__(self):
        self.market_agent = MarketAgent()
        self.finance_agent = FinanceAgent()
        self.compliance_agent = ComplianceAgent()
        self.host_agent = HostAgent()
        
        self.agents = {
            "market": self.market_agent,
            "finance": self.finance_agent,
            "compliance": self.compliance_agent,
            "host": self.host_agent
        }
        
        self.dialogue_log = []
        self.current_round = 0
        self.speaking_queue = Config.SPEAKING_ORDER.copy()
        self.converged = False
    
    def log_message(self, agent_id: str, agent_name: str, content: str, round_num: int):
        message = {
            "timestamp": datetime.now().isoformat(),
            "round": round_num,
            "agent_id": agent_id,
            "agent_name": agent_name,
            "content": content
        }
        self.dialogue_log.append(message)
        print(f"[{round_num}] {agent_name}: {content[:50]}...")
    
    def save_log(self):
        if not os.path.exists(Config.OUTPUT_DIR):
            os.makedirs(Config.OUTPUT_DIR)
        
        with open(Config.LOG_FILE, 'w', encoding='utf-8') as f:
            json.dump(self.dialogue_log, f, ensure_ascii=False, indent=2)
    
    def get_discussion_summary(self) -> str:
        summary = ""
        for msg in self.dialogue_log[-6:]:
            summary += f"{msg['agent_name']}: {msg['content'][:200]}...\n\n"
        return summary
    
    def check_convergence_condition(self) -> bool:
        if self.current_round < Config.MIN_TOTAL_ROUNDS:
            return False
        
        for agent_id in Config.SPEAKING_ORDER:
            if self.agents[agent_id].get_speech_count() < Config.MIN_ROUNDS_PER_AGENT:
                return False
        
        return True
    
    def run_dialogue(self):
        self.log_message("host", "主持人调度Agent", 
                        self.host_agent.start_meeting(Config.TOPIC), 0)
        
        while self.current_round < Config.MAX_ROUNDS and not self.converged:
            self.current_round += 1
            
            for agent_id in self.speaking_queue:
                agent = self.agents[agent_id]
                previous_messages = self.get_discussion_summary()
                
                if agent_id == "market":
                    if agent.get_speech_count() == 0:
                        content = agent.propose_campaign(Config.TOPIC)
                    else:
                        content = agent.refine_proposal(previous_messages)
                elif agent_id == "finance":
                    if agent.get_speech_count() == 0:
                        content = agent.review_budget(previous_messages)
                    else:
                        content = agent.adjust_budget(previous_messages)
                elif agent_id == "compliance":
                    if agent.get_speech_count() == 0:
                        content = agent.review_compliance(previous_messages)
                    else:
                        content = agent.adjust_compliance(previous_messages)
                
                self.log_message(agent_id, agent.name, content, self.current_round)
                
                host_guidance = self.host_agent.guide_next_speaker(
                    content, 
                    self.agents[self.speaking_queue[(self.speaking_queue.index(agent_id)+1)%3]].name
                )
                self.log_message("host", "主持人调度Agent", host_guidance, self.current_round)
            
            if self.check_convergence_condition():
                discussion_summary = self.get_discussion_summary()
                convergence_result = self.host_agent.check_convergence(discussion_summary)
                self.log_message("host", "主持人调度Agent", convergence_result, self.current_round)
                
                if "达成共识" in convergence_result or "结束" in convergence_result:
                    self.converged = True
                    break
        
        if not self.converged:
            stop_reason = f"已达到最大轮次({Config.MAX_ROUNDS}轮)"
            self.log_message("host", "主持人调度Agent", 
                            self.host_agent.stop_discussion(stop_reason), self.current_round)
        
        self.save_log()
        return self.dialogue_log
