from unittest.mock import AsyncMock, patch#Imports tools to replace real functions/classes with fake ones (patch) and simulate async functions (AsyncMock).
#Why: Prevents tests from making slow or costly external API/database calls.
from fastapi.testclient import TestClient#Imports FastAPI's built-in testing client.Why: Allows you to send fake HTTP requests (GET, POST) directly to your app in memory without running a live server.
from app.main import app#Imports the main FastAPI application instance.Why: Needed so TestClient knows which app to route requests to.
from app.tools.web_search import WebSearchError# Imports custom exception classes from your app's tools.Why: Used later in the file to simulate and test how the API handles search failures.
from app.tools.document_search import DocumentSearchError
client = TestClient(app)#nitializes the test client wrapping your FastAPI app.Why: Creates a reusable client object to make requests across all test functions.
def test_research_health():#Defines a test function (pytest automatically discovers functions starting with test_).Why: Groups the logic for testing the /research/health endpoint.

   response=client.get("/research/health")#Sends a simulated HTTP GET request to /research/health.Why: Triggers the health-check route to see how it responds.
   assert response.status_code==200#Checks that HTTP response status code is 200 (OK).Why: Confirms the endpoint is reachable and didn't crash.
   assert response.json()=={"status":"ok"}#Parses the response body as JSON and checks that it matches {"status": "ok"}.Why: Verifies the endpoint returns the exact expected payload.
@patch("app.routes.research.ResearchRepository")#Temporarily replaces ResearchRepository and ResearchAgent inside app.routes.research with mock objects during this test.Why: Isolates the API route so you only test the endpoint logic, not the actual AI agent or database.
@patch("app.routes.research.ResearchAgent")
def test_create_research_success(mock_agent_class, mock_repository_class,):#Defines the test function, receiving the two mocked classes as arguments (passed in bottom-up order from the @patch decorators).Why: Gives the test control over what the fake agent and repository return.
   mock_agent = mock_agent_class.return_value#Grabs fake instance created when route calls ResearchAgent().Why: Allows you to configure methods on that specific instance.
   mock_agent.run= AsyncMock(return_value={"question":"What is AI?", "answer": "Web research:AI\nDocument research:AI", "status":"completed",})#Replaces mock_agent.run with an AsyncMock that resolves to a hardcoded dictionary.Why: Because the route likely uses await agent.run(...), an AsyncMock is required to mimic asynchronous execution.
   mock_result= type("ResearchResult",(),{"id":1,"question":"What is AI?","answer":"Web research:AI\nDocument research:AI","status":"completed",},)()#Dynamically creates a lightweight dummy object pretending to be a ResearchResult database model with attributes like .id and .question.Why: FastAPI's response serialization expects an object with attributes (or a dictionary) matching the response schema.
   mock_repository = mock_repository_class.return_value#Gets the mock repository instance and sets its async create method to return mock_result.Why: Simulates saving the research record to a database and getting back the saved row with id: 1.
   mock_repository.create= AsyncMock(return_value= mock_result)
   response = client.post("/research", json={"question":"What is AI?"},)#Sends a simulated POST request with a JSON body to /research.Why: Triggers the actual endpoint logic using the mocks set up above.
   assert response.status_code == 200#Asserts that the endpoint returns HTTP 200 and the complete expected JSON response.Why: Verifies that the endpoint properly combines the agent's output and the database record into the final API response.
   assert response.json()=={"id":1,"question":"What is AI?","answer":"Web research:AI\nDocument research:AI", "status":"completed",}
   mock_agent.run.assert_awaited_once_with("What is AI?")#Asserts that both async methods were awaited exactly once with the exact expected arguments.Why: Guarantees the endpoint actually passed the user's question to the agent and saved the agent's output to the repository.
   mock_repository.create.assert_awaited_once_with(question="What is AI?", answer="Web research:AI\nDocument research:AI", status="completed",)
def test_create_research_invalid_question():#Sends a very short question ("AI") and checks for HTTP status 422 (Unprocessable Entity).Why: Verifies that Pydantic input validation rejects questions that don't meet minimum length/formatting rules.
   response = client.post("/research",json={"question":"AI"},)
   assert response.status_code==422
@patch("app.api.research.ResearchAgent")
def test_web_search_failure(mock_agent_class):
   mock_agent=mock_agent_class.return_value
   mock_agent.run=AsyncMock(side_effect=WebSearchError("Web search timed out"))
   response = client.post("/research", json={"question":"What is AI?"},)
   assert response.status_code==503
   assert response.json() == {"detail":"Research service temporarily unavailable"}
@patch("app.api.research.ResearchAgent")#Starts setting up a test for when web search fails (likely configuring side_effect = WebSearchError(...) just below the visible screen).Why: Ensures the API handles search errors gracefully (e.g., returning a proper HTTP error status rather than crashing). (Note: Line 27 patches app.api.research instead of app.routes.research from line 12, which may cause the patch to miss if the import path doesn't match).
def test_document_search_failure(mock_agent_class):
   mock_agent= mock_agent_class.return_value
   mock_agent.run=AsyncMock(side_effect=DocumentSearchError("Document search service failed"))
   response=client.post("/research", json={"question":"What is AI?"},)
   assert response.status_code == 503
   assert response.json() == {"detail": "Research service temporarily unavailable"}
