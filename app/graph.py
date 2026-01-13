import sqlite3
import os
from langgraph.graph import StateGraph, END
from langgraph.checkpoint.sqlite import SqliteSaver
from app.schema import CompetitorState
from app.nodes import research_node, analysis_node, reporter_node, critic_node

if not os.path.exists("data"):
    os.makedirs("data")

db_path = "data/agent_memory.db"
conn = sqlite3.connect(db_path, check_same_thread=False)
memory = SqliteSaver(conn)

workflow = StateGraph(CompetitorState)

workflow.add_node("researcher", research_node)
workflow.add_node("analyst", analysis_node)
workflow.add_node("reporter", reporter_node)
workflow.add_node("critic", critic_node)

workflow.set_entry_point("researcher")
workflow.add_edge("researcher", "analyst")
workflow.add_edge("analyst", "reporter")
workflow.add_edge("reporter", "critic")

def router(state: CompetitorState):
    """
    هذه الدالة هي صمام الأمان؛ تقرر بناءً على قيمة is_valid 
    إما إنهاء المهمة أو العودة لجمع بيانات جديدة.
    """

    if state.get("is_valid") is True:
        return "end"
    return "retry"

workflow.add_conditional_edges(
    "critic", 
    router,
    {
        "end": END,         
        "retry": "researcher" 
    }
)

app_graph = workflow.compile(checkpointer=memory)