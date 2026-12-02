from app.repositories.research_repository import ResearchRepository#Imports the ResearchRepository class from the repositories folder.
#Why: Needed to interact with the database (creating and fetching research records) without writing raw database queries inside this service.
from app.services.agent import ResearchAgent#Imports ResearchAgent class.Why: Used as a type hint in __init__ so the class can accept an agent instance (though it is currently unused in the methods below).
from app.services.openai_service import generate_research_plan#Imports the generate_research_plan function.Why: This is the function that actually calls OpenAI to process the user's question and return a result.

class ResearchService:#Defines the ResearchService class.Why: Groups all business logic related to handling research tasks into one reusable component.
   def __init__(self, agent: ResearchAgent,repository: ResearchRepository):#The constructor method that runs when a ResearchService object is created, accepting agent and repository.
#Why: Uses dependency injection so external components (like database connections and AI agents) are passed in rather than hardcoded, making the code easier to test and maintain.

      self.agent = agent#Stores the passed-in agent on the class instance.Why: Makes agent accessible to other methods inside this class.
      self.repository=repository#Stores the passed-in repository on the class instance.Why: Allows methods in this class to save and fetch data using self.repository.
   async def research(self, question:str):#Defines an asynchronous method named research that takes a question string.
#Why: Marked async because calling an external AI API and writing to a database involve waiting for network/I/O operations.

      #generate research plan using OpenAI
      result = await generate_research_plan(question)#Calls generate_research_plan with the question and pauses execution (await) until OpenAI responds, storing the output in result.
#Why: Generates the actual research data (expected to be a dictionary containing "question", "answer", and "status").

      saved_result = await self.repository.create(question=result["question"], answer=result["answer"], status=result["status"])
      #Passes the fields from result into the repository's create method and waits for it to finish saving.
#Why: Persists the AI-generated output into your database so it isn't lost after the request finishes.

      return saved_result#Returns newly saved database record.Why: Sends saved object(which likely now includes generated database id or timestamp) back to whichever API route or function called research().
   async def get_by_id(self, research_id: int):# Defines an asynchronous method that accepts an integer research_id.
#Why: Provides a clean service-level method to look up a single past research entry.

      return await self.repository.get_by_id(research_id)#Calls the repository's get_by_id method, waits for the database lookup, and returns the result.
#Why: Delegates the database query to the repository layer while keeping the API controller decoupled from direct database access.

