import pytest#Imports the pytest testing framework.Why: Needed to use @pytest.mark.asyncio and run automated tests.

from app.repositories.research_repository import ResearchRepository#Imports the ResearchRepository class from your project's repository module.Why: This is the specific class being tested.
@pytest.mark.asyncio#A decorator telling pytest that the function below is asynchronous.Why: Standard pytest only runs synchronous functions; this allows pytest to await database operations.
async def test_create_research(db_session):#Defines the test function and injects a db_session fixture.Why: pytest automatically looks for a db_session fixture (usually defined in conftest.py) to provide a clean, temporary test database connection.
   repository = ResearchRepository(db_session)#Creates a new instance of ResearchRepository, passing in the test database session.Why: Initializes the repository so you can call its database methods.
   research = await repository.create(question="How to test FastAPI?", answer="install pytest", status="completed")#Calls the .create() method asynchronously to insert a new record into the database and stores the returned object in research.Why: Tests the repository's insertion logic with sample data.
   assert research.id is not None
   assert research.answer == "install pytest"
   assert research.question == "How to test FastAPI?"
   assert research.status == "completed"
@pytest.mark.asyncio
async def test_get_research(db_session):#
   repository = ResearchRepository(db_session)
   created = await repository.create(question="How to test FastAPI?", answer="install pytest", status="completed")
   result= await repository.get_by_id(created.id)
   assert result is not None
   assert result.id == created.id

@pytest.mark.asyncio
async def test_get_research_not_found(db_session):#
   repository= ResearchRepository(db_session)
   result = await repository.get_by_id(0)
   assert result is None
