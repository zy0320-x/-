import os
import json
from orchestrator.dialogue_manager import DialogueManager
from utils.report_generator import ReportGenerator
from config.config import Config

def get_simulation_data():
    return [
        {"timestamp": "2026-07-20T10:00:00", "round": 0, "agent_id": "host", "agent_name": "Host Agent", "content": "Good morning everyone. Today we will discuss the online promotion campaign for 'Short Video AI Tool New Product Launch'. Let's start with the Marketing Agent to propose initial ideas."},
        {"timestamp": "2026-07-20T10:05:00", "round": 1, "agent_id": "market", "agent_name": "Marketing Agent", "content": "I propose an 'AI Creation Challenge' theme with three phases: Pre-heating phase (7 days) with teaser videos on short video platforms; Burst phase (3 days) with UGC creation contest and attractive prizes; Sustained phase (14 days) with featured works for secondary dissemination. Channels cover Douyin, Kuaishou, Bilibili, Xiaohongshu. Plan to invite 20 top KOLs and 50 mid-tier influencers. User viral mechanics include inviting friends for free trial and sharing excellent works for traffic rewards."},
        {"timestamp": "2026-07-20T10:06:00", "round": 1, "agent_id": "host", "agent_name": "Host Agent", "content": "Marketing Agent has proposed a complete three-phase promotion plan with 'AI Creation Challenge' theme and multi-platform strategy. Next, please Finance Agent conduct cost assessment."},
        {"timestamp": "2026-07-20T10:10:00", "round": 1, "agent_id": "finance", "agent_name": "Finance Agent", "content": "Cost breakdown: KOL fees approx 800K (2 top KOLs × 200K each + 40 mid-tier × 15K each), influencer collaboration 150K, prize costs 200K, platform placement 500K, total approx 1.65M. Budget range suggested: 1.5M - 1.8M. Expected ROI: 1:3.2. Risk: KOL performance uncertainty, recommend 10% contingency budget."},
        {"timestamp": "2026-07-20T10:11:00", "round": 1, "agent_id": "host", "agent_name": "Host Agent", "content": "Finance Agent estimated total cost around 1.65M with budget range 1.5M-1.8M, and pointed out KOL performance risks. Next, please Compliance Agent conduct compliance review."},
        {"timestamp": "2026-07-20T10:15:00", "round": 1, "agent_id": "compliance", "agent_name": "Compliance Agent", "content": "Review findings: 1) Prize value exceeds legal limit, needs adjustment; 2) Avoid absolute terms like 'best', 'No.1' in promotional content; 3) User data collection needs explicit consent; 4) Copyright ownership must be clarified in activity rules. Suggest modifying rules to comply with legal limits and improve privacy policy."},
        {"timestamp": "2026-07-20T10:16:00", "round": 1, "agent_id": "host", "agent_name": "Host Agent", "content": "Compliance Agent raised four rectification suggestions regarding prize limits, promotional language, data privacy, and copyright. Next round, please Marketing Agent optimize the plan based on feedback."},
        {"timestamp": "2026-07-20T10:20:00", "round": 2, "agent_id": "market", "agent_name": "Marketing Agent", "content": "Optimized plan: 1) Adjust prizes within legal limits, add more honorary awards; 2) Replace absolute terms with 'leading', 'innovative'; 3) Add privacy policy popup on activity page; 4) Clarify user retains copyright, platform gets non-exclusive usage rights. Also reduced top KOL count from 20 to 15, saving approx 300K."},
        {"timestamp": "2026-07-20T10:21:00", "round": 2, "agent_id": "host", "agent_name": "Host Agent", "content": "Marketing Agent has optimized the plan, addressing compliance issues and reducing costs. Please Finance Agent re-evaluate."},
        {"timestamp": "2026-07-20T10:25:00", "round": 2, "agent_id": "finance", "agent_name": "Finance Agent", "content": "Recalculated total cost approx 1.35M, within budget range. ROI improved to 1:3.8. Suggest reducing contingency budget from 10% to 5%, saving approx 67.5K. Also recommend optimizing placement strategy, prioritizing platforms with higher ROI."},
        {"timestamp": "2026-07-20T10:26:00", "round": 2, "agent_id": "host", "agent_name": "Host Agent", "content": "Finance Agent approved the optimized plan, cost reduced to 1.35M, ROI improved to 1:3.8. Please Compliance Agent verify rectification."},
        {"timestamp": "2026-07-20T10:30:00", "round": 2, "agent_id": "compliance", "agent_name": "Compliance Agent", "content": "Verification completed: Prize value within regulations, promotional language revised, privacy policy improved, copyright ownership clarified. Activity rules compliance meets standards, can proceed."},
        {"timestamp": "2026-07-20T10:31:00", "round": 2, "agent_id": "host", "agent_name": "Host Agent", "content": "Compliance Agent confirmed all rectifications completed. Round 3 for final confirmation, please all agents express final opinions."},
        {"timestamp": "2026-07-20T10:35:00", "round": 3, "agent_id": "market", "agent_name": "Marketing Agent", "content": "Plan is optimized and complete. Theme is clear, process is well-designed, channels are comprehensive, viral mechanics are reasonable. Agree to final plan."},
        {"timestamp": "2026-07-20T10:36:00", "round": 3, "agent_id": "host", "agent_name": "Host Agent", "content": "Marketing Agent agrees to final plan. Please Finance Agent confirm."},
        {"timestamp": "2026-07-20T10:37:00", "round": 3, "agent_id": "finance", "agent_name": "Finance Agent", "content": "Cost accounting is reasonable, budget is controllable, ROI expectation is good. Agree to final plan."},
        {"timestamp": "2026-07-20T10:38:00", "round": 3, "agent_id": "host", "agent_name": "Host Agent", "content": "Finance Agent agrees to final plan. Please Compliance Agent confirm."},
        {"timestamp": "2026-07-20T10:39:00", "round": 3, "agent_id": "compliance", "agent_name": "Compliance Agent", "content": "Compliance review passed, all risk points addressed. Agree to final plan."},
        {"timestamp": "2026-07-20T10:40:00", "round": 3, "agent_id": "host", "agent_name": "Host Agent", "content": "Marketing, Finance, and Compliance all agreed to final plan, consensus reached! Meeting adjourned. This discussion has formed a complete online promotion plan for Short Video AI Tool New Product Launch, covering activity theme, execution process, budget range, and compliance standards, with feasibility for implementation."}
    ]

def save_dialogue_log(dialogue_log):
    if not os.path.exists(Config.OUTPUT_DIR):
        os.makedirs(Config.OUTPUT_DIR)
    
    with open(Config.LOG_FILE, 'w', encoding='utf-8') as f:
        json.dump(dialogue_log, f, ensure_ascii=False, indent=2)

def main():
    print("=" * 60)
    print("Multi-Agent Roundtable Collaboration System")
    print("Short Video AI Tool New Product Launch")
    print("=" * 60)
    print()
    
    USE_SIMULATION = True

    if USE_SIMULATION:
        print("[INFO] Using simulation data for demonstration...")
        print()
        dialogue_log = get_simulation_data()
        save_dialogue_log(dialogue_log)
    elif Config.OPENAI_API_KEY and not Config.OPENAI_API_KEY.startswith("sk-proj-your"):
        dialogue_manager = DialogueManager()
        print("Starting multi-agent roundtable dialogue...")
        print("=" * 60)
        dialogue_log = dialogue_manager.run_dialogue()
    else:
        print("[INFO] No valid API Key configured, using simulation data...")
        print()
        dialogue_log = get_simulation_data()
        save_dialogue_log(dialogue_log)
    
    print("=" * 60)
    print("Dialogue complete! Generating report...")
    
    report = ReportGenerator.generate_report(dialogue_log)
    
    print("=" * 60)
    print("Report generated!")
    print("=" * 60)
    print()
    
    print("=" * 60)
    print("              Agent Dialogue Log (Full Multi-Round Record)")
    print("=" * 60)
    print()
    
    for msg in dialogue_log:
        print(f"[Round {msg['round']}] {msg['agent_name']}")
        print(f"Time: {msg['timestamp']}")
        print(f"Content: {msg['content']}")
        print("-" * 60)
    
    print()
    print("=" * 60)
    print("    Structured Plan Document (Views, Controversies, Consensus, Optimizations)")
    print("=" * 60)
    print()
    print(report)
    
    print()
    print(f"Dialogue log saved: output/dialogue_log.json")
    print(f"Promotion plan saved: output/promotion_plan.md")
    print("=" * 60)

if __name__ == "__main__":
    main()