"""第3回: Pydantic AI 版と同じ指示・ツールを使う ADK エージェント。"""

from google.adk.agents import Agent

from app import tools
from app.agent import INSTRUCTIONS

# 第3回のツールをそのまま渡す。第5回以降の版では資料検索も揃える。
agent_tools = [tools.search_glossary, tools.get_lecture_summary, tools.make_quiz]
if hasattr(tools, "search_materials"):
    agent_tools.insert(0, tools.search_materials)

root_agent = Agent(
    model="gemini-3.5-flash-lite",
    name="glossary_agent",
    instruction=INSTRUCTIONS,
    tools=agent_tools,
)
