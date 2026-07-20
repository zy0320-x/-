import os
from dotenv import load_dotenv

load_dotenv()

class Config:
    OPENAI_API_KEY = os.getenv("OPENAI_API_KEY", "")
    OPENAI_MODEL = os.getenv("OPENAI_MODEL", "qwen3.7-plus")
    OPENAI_API_BASE = os.getenv("OPENAI_API_BASE", "https://ws-4sshr86klg08v7hl.cn-beijing.maas.aliyuncs.com/compatible-mode/v1")
    
    MAX_ROUNDS = 20
    MIN_ROUNDS_PER_AGENT = 3
    MIN_TOTAL_ROUNDS = 10
    
    TOPIC = "Short Video AI Tool New Product Launch Online Promotion Campaign"
    
    AGENTS = {
        "market": "Marketing Agent",
        "finance": "Finance Agent",
        "compliance": "Compliance Agent",
        "host": "Host Agent"
    }
    
    SPEAKING_ORDER = ["market", "finance", "compliance"]
    
    OUTPUT_DIR = "output"
    LOG_FILE = os.path.join(OUTPUT_DIR, "dialogue_log.json")
    REPORT_FILE = os.path.join(OUTPUT_DIR, "promotion_plan.md")
