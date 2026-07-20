from openai import OpenAI
from config.config import Config

class BaseAgent:
    def __init__(self, agent_id: str, name: str, prompt_path: str):
        self.agent_id = agent_id
        self.name = name
        self.prompt = self._load_prompt(prompt_path)
        self.client = OpenAI(
            api_key=Config.OPENAI_API_KEY,
            base_url=Config.OPENAI_API_BASE
        )
        self.conversation_history = []
        self.speech_count = 0
    
    def _load_prompt(self, prompt_path: str) -> str:
        with open(prompt_path, 'r', encoding='utf-8') as f:
            return f.read()
    
    def add_message(self, role: str, content: str):
        self.conversation_history.append({
            "role": role,
            "content": content
        })
    
    def generate_response(self, context: str = "") -> str:
        messages = [
            {"role": "system", "content": self.prompt},
        ]
        
        if context:
            messages.append({"role": "user", "content": context})
        
        for msg in self.conversation_history[-5:]:
            messages.append(msg)
        
        try:
            response = self.client.chat.completions.create(
                model=Config.OPENAI_MODEL,
                messages=messages,
                temperature=0.7,
                max_tokens=1500
            )
            content = response.choices[0].message.content.strip()
            self.speech_count += 1
            self.add_message("assistant", content)
            return content
        except Exception as e:
            return f"[{self.name}] 生成响应失败: {str(e)}"
    
    def get_speech_count(self) -> int:
        return self.speech_count
