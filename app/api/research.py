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
from sqlalchemy import text #imports SQLAlchemy's text() wrapper for raw SQL strings.Used in the commented-out test route at the bottom to safely execute a raw SELECT 1 query
router = APIRouter()#Creates a new FastAPI router instance.Why:Allows these endpoints to be defined in a modular file and later attached to the main FastAPI app (likely with a prefix like /research).
@router.get("/health")# A decorator registering the function below to handle HTTP GET requests at /health. Why:Exposes a standard endpoint for uptime monitors or load balancers to verify the service is running.
async def research_health():#Defines an asynchronous handler function for the health route. Why:async allows FastAPI to handle this lightweight check concurrently without blocking other traffic.
   return {"status": "ok"}#Returns a JSON dictionary indicating healthy status. Why:Gives monitoring tools a predictable 200 OK response body to confirm the API is alive.
@router.post("",response_model=ResearchResponse)#Registers an HTTP POST route at the router's root path ("") and enforces ResearchResponse as the output format.
#Why: POST is used because the client is sending data to create a new research record; response_model guarantees the returned data matches the expected schema.
async def create_research(request:ResearchRequest, db:AsyncSession=Depends(get_db),):# Defines the endpoint function, expecting a validated ResearchRequest JSON body and injecting an AsyncSession via Depends(get_db).
#Why: Automatically validates that the user sent a properly formatted question and supplies an active database session.
   repository= ResearchRepository(db)#Instantiates the repository, passing in the active database session.Why: Gives the repository layer database access so it can save the research results.
   agent = ResearchAgent()#Instantiates the ResearchAgent.Why: Prepares the AI agent that will perform the actual information gathering and synthesis.
   service=ResearchService(agent=agent,repository=repository,)#Instantiates ResearchService by injecting both the agent and repository into it.
#Why: Follows dependency injection principles, wiring together the AI logic and database persistence into one orchestrator.
   try:#Starts a try block to monitor the upcoming code for exceptions.Why: External API calls (OpenAI, web search) can fail unpredictably, so errors must be intercepted.
      result = await service.research(request.question)# Calls the asynchronous research() method with the user's question and waits (await) for it to finish.
#Why: Executes the core research task while freeing up the server thread to handle other users while waiting on network/AI responses.
   except RateLimitError:#Catches OpenAI's RateLimitError if thrown during service.research().Why:Specifically isolates OpenAI quota/rate-limit issues from generic server crashes.
    raise HTTPException(
        status_code=429,
        detail="OpenAI API quota exhausted. Please check API billing.")#Raises a FastAPI HTTPException with status code 429 (Too Many Requests) and a clear message.
#Why: Translates an internal backend exception into a standard HTTP client error explaining why the request couldn't be fulfilled.
   except(WebSearchError, DocumentSearchError):#Catches either a WebSearchError or a DocumentSearchError.Why: Groups both tool-level search failures together since they share the same fallback behavior.
      raise HTTPException(status_code=503,detail="Research service temporarily unavailable")#Raises an HTTPException with status code 503 (Service Unavailable).
#Why: Informs the client that a downstream dependency (search tool) is temporarily down without exposing sensitive internal stack traces.
   return ResearchResponse(id=result.id,question=result.question, answer=result.answer, status=result.status)#Constructs and returns a ResearchResponse object populated with fields from result.
#Why: Sends the structured research output (ID, question, AI answer, and status) back to the client as JSON.
""" @router.get("/test-db")
async def test_db(db:AsyncSession = Depends(get_db)):#runs SELECT 1 against the database and returns {"database": "connected", "rs.iresult": result.scalar()}.
#Why: It was used during local development to verify that the async database connection worked
   result = await db.execute(text("SELECT 1"))
   return {"database":"connected", "r8.iesult": result.scalar(),} """
@router.get("/test-repository/{research_id}")#Registers a GET endpoint with a dynamic path parameter {research_id}.Why: Allows developers to test fetching a specific record directly by passing its ID in the URL.
async def test_repository(research_id: int, db: AsyncSession = Depends(get_db),):#Defines the async route function, validating that research_id is an integer and injecting the database session.
#Why: Automatically rejects non-integer IDs with a 422 validation error and provides database access.
    repository = ResearchRepository(db)#Instantiates the ResearchRepository class, passing the database session into it.
#Why: Separates raw database query logic from the API routing layer (Repository Pattern).
    result = await repository.get_by_id(research_id)#Calls the repository's async method to look up the record matching research_id.
#Why: Fetches the specific research row from the database without blocking other incoming requests.
    if result is None:#Checks whether the database query returned None.Why: Handles cases where no record exists for the requested ID.
        return {"found": False,
            "research_id": research_id,}#Returns a JSON dictionary stating the record was not found along with the queried ID.
#Why: Provides clear diagnostic feedback for testing without throwing a 404 exception.
    return {
        "found": True,
        "id": result.id,
        "question": result.question,
        "status": result.status,}#Returns a JSON dictionary containing found: True and key attributes from the retrieved database object.
#Why: Confirms the repository layer is properly mapping database columns to Python object attributes.
@router.get("/{research_id}", response_model=ResearchResponse)# Registers the main GET endpoint for retrieving a research item by ID and enforces the ResearchResponse schema on the output.
#Why: Guarantees the response matches the documented API contract and automatically filters out unintended fields.
async def get_research(research_id:int, db:AsyncSession = Depends(get_db)):#Declares the async route handler with a typed research_id integer parameter and an injected database session.
#Why: Handles incoming client requests for a specific research result asynchronously.
   repository = ResearchRepository(db)#Creates an instance of ResearchRepository bound to the current database session.
#Why: Prepares the data-access layer needed by the business logic service. 
   service= ResearchService(agent=ResearchAgent,repository=repository)#Instantiates ResearchService, injecting both the ResearchAgent and the repository.
#Why: Encapsulates business logic inside a dedicated service layer rather than putting it directly in the API route.
   result = await service.get_by_id(research_id)#Asynchronously requests the research record through the service layer.
#Why: Allows the service to apply any business rules, caching, or formatting before returning the data.
   if result is None:#Checks if the requested research record does not exist.Why: Prevents AttributeError crashes when trying to read fields like result.id on None.
      raise HTTPException(status_code=404,detail="Research not found",)#Raises a standard HTTP 404 Not Found error with a descriptive message.
#Why: Follows REST API standards to tell the client that the requested resource ID does not exist.
   return ResearchResponse(id=result.id,question=result.question, answer=result.answer, status=result.status)#Populates and returns the ResearchResponse object using the data retrieved from result.
#Why: Delivers the complete research question, generated answer, and status to the client.



