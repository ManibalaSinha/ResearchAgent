from app.models.research import ResearchResult#Imports the ResearchResult database model (table definition) from your application's models folder.
#Why: Needed so the repository knows the structure of the data it is saving and querying.
from sqlalchemy.ext.asyncio import AsyncSession#Imports SQLAlchemy's asynchronous session class.Why: Used for type hinting to ensure the database connection supports non-blocking (async/await) operations.

from sqlalchemy import select#Imports the select SQL query builder function.Why: Needed to construct database SELECT queries using Python syntax instead of raw SQL.

class ResearchRepository:#Defines the ResearchRepository class.Why: Follows the Repository Pattern, keeping database logic separate from your main business or API logic.

   def __init__(self, db: AsyncSession):#The class constructor, which accepts an AsyncSession object named db.
#Why: Uses dependency injection to pass an active database session into the repository whenever it is instantiated.

      self.db=db#Stores the passed db session as an instance attribute.Why: Makes the database session accessible to all methods inside this class.

   async def create(self, question:str, answer:str, status:str):#Defines an asynchronous method named create that takes three strings (question, answer, and status).
#Why: Provides a clean interface to save a new research entry into the database without blocking the application.

      result = ResearchResult(question=question, answer=answer, status=status,)#Instantiates a new ResearchResult object populated with the passed arguments.
#Why: Creates a Python representation of the new database row before saving it.

      self.db.add(result)#Stages the new result object in the current database session.Why: Tells SQLAlchemy to track this new record so it gets inserted during the next commit.

      await self.db.commit()#Asynchronously executes the transaction, writing the staged record to the actual database.Why: Without commit(), the data stays in memory and is never permanently saved.

      await self.db.refresh(result)#Reloads the result object's attributes from the database.Why: Populates database-generated fields (like an auto-incrementing id or created_at timestamp) onto your Python object.

      return result#Returns the newly created and refreshed ResearchResult instance.Why: Allows the calling code (such as an API endpoint) to immediately access the saved data and its generated ID.

   async def get_by_id(self, research_id:int):#Defines an asynchronous method that accepts an integer research_id.Why: Provides a dedicated function to look up a single record by its primary key.

      result=await self.db.execute(select(ResearchResult).where(ResearchResult.id == research_id))#Builds a query (SELECT * FROM research_results WHERE id = research_id) and executes it asynchronously against the database.
#Why: Retrieves the matching database row without freezing the server while waiting for disk/network I/O.
      return result.scalar_one_or_none()#Extracts and returns the single ResearchResult object from the query result, or None if no match was found.
#Why: Unwraps the raw SQLAlchemy result tuple into a clean Python model object, safely avoiding errors if the ID doesn't exist.
