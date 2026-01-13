import json
import os
from dotenv import load_dotenv
from langchain_openai import ChatOpenAI
from langchain_community.tools.tavily_search import TavilySearchResults
from app.schema import CompetitorState
from app.prompts import (
    RESEARCH_PLANNER_PROMPT, 
    SWOT_ANALYST_PROMPT, 
    STRATEGIC_REPORT_PROMPT, 
    CRITIC_PROMPT
)

load_dotenv()

model = ChatOpenAI(
    model=os.getenv("LLM_MODEL_NAME", "openai/gpt-4o"),
    temperature=0,
    openai_api_key=os.getenv("OPENAI_API_KEY"),
    base_url="https://openrouter.ai/api/v1",
    default_headers={
        "HTTP-Referer": "http://localhost:8000",
        "X-Title": "Arabic Business Intelligence Agent"
    }
)

search_tool = TavilySearchResults(max_results=3)

def research_node(state: CompetitorState):
    print("\n🔍 [1] جاري جمع البيانات الاستقصائية...")
    competitor = state["competitor_name"]
    market = state["target_market"]
    
    prompt = RESEARCH_PLANNER_PROMPT.format(competitor_name=competitor, target_market=market)

    response = model.invoke(prompt + " .اجعل استعلامات البحث باللغتين العربية والإنجليزية لضمان أفضل النتائج")
    
    queries = [q.strip().lstrip('0123456789.- ') for q in response.content.split("\n") if q.strip()]
    
    all_results = []
    for query in queries[:3]: 
        print(f"📡 استقصاء: {query}")
        try:
            res = search_tool.invoke({"query": query})
            all_results.append(str(res))
        except: 
            continue
    
    return {"raw_data": all_results, "research_queries": queries}

def analysis_node(state: CompetitorState):
    print("📊 [2] تحليل SWOT الاستراتيجي...")
    prompt = SWOT_ANALYST_PROMPT.format(
        competitor_name=state["competitor_name"], 
        raw_data="\n\n".join(state["raw_data"])
    )
    
    response = model.invoke(prompt + " .يجب أن يكون الرد بتنسيق JSON وباللغة العربية الفصحى فقط")
    
    content = response.content.replace("```json", "").replace("```", "").strip()
    try:
        swot_data = json.loads(content)
    except:
        swot_data = {"تحليل": content}
    return {"swot_analysis": swot_data}

def reporter_node(state: CompetitorState):
    print("📝 [3] صياغة التقرير الاستراتيجي النهائي...")
    prompt = STRATEGIC_REPORT_PROMPT.format(
        competitor_name=state["competitor_name"],
        target_market=state["target_market"],
        swot_analysis=json.dumps(state["swot_analysis"], ensure_ascii=False)
    )
    
    response = model.invoke(prompt + " .استخدم لغة عربية اقتصادية راقية وتنسيق Markdown متميز")
    return {"strategic_report": response.content}

def critic_node(state: CompetitorState):
    print("⚖️ [4] مراجعة الجودة والتحكم في دورة العمل...")
    
    current_rev = state.get("revision_number") or 0
    max_allowed = state.get("max_revisions") or 1
    
    prompt = CRITIC_PROMPT.format(
        competitor_name=state["competitor_name"],
        strategic_report=state["strategic_report"]
    )
    response = model.invoke(prompt)
    
    feedback = response.content.upper()
    is_approved = "APPROVE" in feedback

    if is_approved or current_rev >= max_allowed:
        log_msg = "✅ تم الاعتماد" if is_approved else f"🛑 إيقاف تلقائي (تجاوز {max_allowed} مراجعات)"
        print(f"--- {log_msg} ---")
        return {"is_valid": True, "revision_number": current_rev + 1}
    
    print(f"❌ طلب تحسين التقرير (محاولة {current_rev + 1} من {max_allowed})")
    return {"is_valid": False, "revision_number": current_rev + 1}