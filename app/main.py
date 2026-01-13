import uvicorn
from fastapi import FastAPI, HTTPException
from app.schema import CompetitorRequest, CompetitorResponse
from app.graph import app_graph

app = FastAPI(
    title="Competitor Intelligence Agent API",
    description="AI-driven competitor analysis system using LangGraph and FastAPI"
)

@app.post("/analyze", response_model=CompetitorResponse)
async def run_analysis(request: CompetitorRequest):
    """
    Endpoint to trigger the competitor analysis workflow.
    It takes competitor name and market, then performs research, SWOT analysis, and reporting.
    """
    try:
    
        initial_state = {
            "competitor_name": request.competitor_name,
            "target_market": request.target_market,
            "max_revisions": request.max_revisions,
            "revision_number": 0, 
            "raw_data": [],
            "research_queries": [],
            "is_valid": False
        }
        
        
        config = {"configurable": {"thread_id": request.thread_id}}
        
        final_result = app_graph.invoke(initial_state, config=config)
        
    
        if "strategic_report" not in final_result or not final_result["strategic_report"]:
            raise ValueError("The agent failed to generate a strategic report.")

        return CompetitorResponse(
            competitor_name=final_result["competitor_name"],
            target_market=final_result.get("target_market", "Global"),
            swot_analysis=final_result["swot_analysis"],
            strategic_report=final_result["strategic_report"],
            status="Success"
        )
        
    except Exception as e:
        
        print(f"Technical Error: {str(e)}")
        raise HTTPException(status_code=500, detail=f"Internal Server Error: {str(e)}")

if __name__ == "__main__":
    
    uvicorn.run(app, host="0.0.0.0", port=8000)