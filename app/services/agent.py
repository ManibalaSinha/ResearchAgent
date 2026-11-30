from app.tools.web_search import web_search #
Imports `web_search` function from `app/tools/web_search.py`.
- **Why:** Makes web-search functionality available to this service.

from app.tools.document_search import document_search#Imports the `document_search` function from `app/tools/document_search.py`.
- **Why:** Makes document-search functionality available to this service

class ResearchAgent:#Defines the `ResearchAgent` class.
- **Why:** Organizes both search tools and the logic that combines their results.

   def __init__(self):#Defines the class constructor, called automatically when `ResearchAgent()` is created.
- **Why:** Initializes the agent’s state and dependencies.

      self.tools={"web_search": web_search, "document_search":document_search}#Creates a dictionary mapping tool names to their corresponding functions.
- **Why:** Provides a simple, centralized way to select and call search tools by name.


   async def run(self, question):#Defines an asynchronous method that accepts a research `question`.
- **Why:** Allows searches to run through `await` without blocking the application while external operations finish.


      web_result = await self.tools["web_search"](question)#Looks up `web_search` in `self.tools`, calls it with `question`, and awaits the result.
- **Why:** Performs a web-based search for the supplied question.

      document_result= await
 self.tools["document_search"](question) # Looks up `document_search`, calls it with `question`, and awaits the result.
- **Why:** Searches the available documents for the supplied question.

  
      return { "question" : question, "answer" : (f"Web research:{web_result}\n" f"Document search:{document_result}"), "status" : "completed"}#
   Returns a dictionary containing the original question, combined search results, and a status.
- **Why:** Produces a consistent response with:
  - `question`: the query submitted by the caller.
  - `answer`: an explanatory string containing web and document results separated by a newline.
  - `status`: `"completed"` to indicate both operations finished.


Although each search is awaited sequentially, the document search begins only after the web search finishes.
