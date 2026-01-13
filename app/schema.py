from typing import TypedDict, List, Dict, Optional
from pydantic import BaseModel, Field

class CompetitorState(TypedDict):
    competitor_name: str
    target_market: str
    research_queries: List[str]
    raw_data: List[str]
    swot_analysis: Dict
    strategic_report: str
    
    is_valid: Optional[bool]
    revision_number: Optional[int]
    max_revisions: Optional[int]

class CompetitorRequest(BaseModel):
    competitor_name: str = Field(..., description="اسم المنافس المراد تحليله", example="Salla")
    target_market: str = Field(default="Saudi Arabia", description="السوق المستهدف", example="GCC E-commerce")
    max_revisions: Optional[int] = Field(default=2, ge=1, le=5, description="الحد الأقصى لمحاولات التحسين")
    thread_id: str = Field(default="session_001", description="معرف فريد للجلسة لحفظ الذاكرة")

class CompetitorResponse(BaseModel):
    competitor_name: str
    target_market: str
    swot_analysis: Dict
    strategic_report: str
    status: str = Field(default="success")