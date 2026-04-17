from google.adk.agents.llm_agent import Agent
from pathlib import Path
from dungeon.map import DUNGEON
from dungeon.state import GAME_STATE

BASE_DIR = Path(__file__).parent
PROMPT_PATH = BASE_DIR / "prompts" / "system_prompt.txt"

system_prompt = PROMPT_PATH.read_text(encoding="utf-8")
root_agent = Agent(
    model="gemini-2.5-flash",
    name="root_agent",
    description="Narrador de dungeon crawling com sistema simples de Habilidade, Energia e Sorte, com rolagens em d6.",
    instruction=system_prompt
    
)