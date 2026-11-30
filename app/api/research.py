from fastapi import APIRouter,Depends, HTTPException#imports routing, dependency injection, and error-handling utilities from FastAPI.To group routes cleanly, inject database sessions, and return standard HTTP error codes.
from openai import RateLimitError#imports the specific quota/rate-limit exception from the OpenAI library.To catch OpenAI billing or rate-limit failures gracefully instead of crashing the server.
from sqlalchemy.ext.asyncio import AsyncSession#imports the asynchronous database session type from SQLAlchemy.For type-hinting the database connection so database operations don't block other requests.
from app.core.database.connection.session import get_db#To open and safely close a database session for each incoming API request.
from app.schemas.research import ResearchResponse, ResearchRequest#Imports Pydantic data models for incoming and outgoing data.To automatically validate incoming JSON payloads and format the outgoing API responses.
from app.services.research_service import ResearchService#imports the core business logic class ResearchService.To keep route handlers thin by delegating the actual research workflow to a dedicated service layer.
from app.services.agent import ResearchAgent#Imports the AI agent class ResearchAgent.To encapsulate the AI/LLM logic responsible.for answering research questions. 
from app.repositories.research_repository import ResearchRepository#imports the data-access class.To separate raw database queries (saving/fetching research) from business logic. 
from app.tools.document_search import DocumentSearchError#Imports a custom exception for document search failures.To handle errors if internal document retrieval breaks during a query.
from app.tools.web_search import WebSearchError #Imports a custom exception for web search failures.To handle errors if external web scraping/searching fails during a query.
from sqlalchemy import text#imports SQLAlchemy's text() wrapper for raw SQL strings.Used in the commented-out test route at the bottom to safely execute a raw SELECT 1 query

router = APIRouter()
@router.get("/health")
async def research_health():
   return {"status": "ok"}

@router.post("",response_model=ResearchResponse)
async def create_research(request:ResearchRequest, db:AsyncSession=Depends(get_db),):
   repository= ResearchRepository(db)
   agent = ResearchAgent()
   service=ResearchService(agent=agent,repository=repository,)
   try:
      result = await service.research(request.question)
   except RateLimitError:
    raise HTTPException(
        status_code=429,
        detail="OpenAI API quota exhausted. Please check API billing.")
   except(WebSearchError, DocumentSearchError):
      raise HTTPException(status_code=503,detail="Research service temporarily unavailable")
   return ResearchResponse(id=result.id,question=result.question, answer=result.answer, status=result.status)

""" @router.get("/test-db")
async def test_db(db:AsyncSession = Depends(get_db)):
   result = await db.execute(text("SELECT 1"))
   return {"database":"connected", "r8.iesult": result.scalar(),} """
@router.get("/test-repository/{research_id}")
async def test_repository(research_id: int, db: AsyncSession = Depends(get_db),):
    repository = ResearchRepository(db)
    result = await repository.get_by_id(research_id)
    if result is None:
        return {            "found": False,
            "research_id": research_id,        }
    return {
        "found": True,
        "id": result.id,
        "question": result.question,
        "status": result.status,    }
@router.get("/{research_id}", response_model=ResearchResponse)
async def get_research(research_id:int, db:AsyncSession = Depends(get_db)):
   repository = ResearchRepository(db) 
   service= ResearchService(agent=ResearchAgent,repository=repository)
   result = await service.get_by_id(research_id)
   if result is None:
      raise HTTPException(status_code=404,detail="Research not found",)
   return ResearchResponse(id=result.id,question=result.question, answer=result.answer, status=result.status)


