import os
import json
from config.config import Config

class ReportGenerator:
    @staticmethod
    def generate_report(dialogue_log):
        if not os.path.exists(Config.OUTPUT_DIR):
            os.makedirs(Config.OUTPUT_DIR)
        
        initial_views = []
        controversies = []
        consensus = []
        optimizations = []
        
        for msg in dialogue_log:
            content = msg['content']
            agent_name = msg['agent_name']
            
            if msg['round'] <= 2:
                initial_views.append(f"**{agent_name}**:\n{content}")
            
            if "disagree" in content.lower() or "risk" in content.lower() or "problem" in content.lower() or "issue" in content.lower():
                controversies.append(f"**{agent_name}**: {content[:300]}")
            
            if "agree" in content.lower() or "approve" in content.lower() or "consensus" in content.lower():
                consensus.append(f"**{agent_name}**: {content[:300]}")
            
            if "optimize" in content.lower() or "suggest" in content.lower() or "improve" in content.lower():
                optimizations.append(f"**{agent_name}**: {content[:300]}")
        
        report = f"""# Short Video AI Tool New Product Launch Online Promotion Plan

## 1. Initial Views

{chr(10).join(initial_views)}

## 2. Discussion Controversies

{chr(10).join(controversies) if controversies else "No major controversies"}

## 3. Final Consensus

{chr(10).join(consensus) if consensus else "Consensus not fully reached"}

## 4. Implementation Optimizations

{chr(10).join(optimizations) if optimizations else "No specific optimization suggestions"}

---

**Total Rounds**: {dialogue_log[-1]['round']}
**Generated**: {dialogue_log[-1]['timestamp']}
**Agents**: Marketing Agent, Finance Agent, Compliance Agent, Host Agent
"""
        
        with open(Config.REPORT_FILE, 'w', encoding='utf-8') as f:
            f.write(report)
        
        return report
    
    @staticmethod
    def load_log(file_path=None):
        if file_path is None:
            file_path = Config.LOG_FILE
        
        with open(file_path, 'r', encoding='utf-8') as f:
            return json.load(f)