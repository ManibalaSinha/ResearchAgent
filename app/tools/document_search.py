import asyncio#Imports Python's built-in asyncio library.Why: to run asynchronous code, for async database/API calls).

class DocumentSearchError(Exception): pass#Defines custom exception class named DocumentSearchError that inherits from Python's base Exception class.
#Why: Allows other parts of the application to specifically catch and handle errors related to document searching.

DOCUMENTS = [
    "FastAPI is a Python framework for building APIs.",
    "FastAPI supports asynchronous endpoints.",
    "PostgreSQL is a relational database."
]#Creates a constant list (DOCUMENTS) containing three hardcoded text strings.Why: Acts as simple mock database or in-memory data store to test the search functionality without needing a real database connection.

async def document_search(query: str):#Defines an asynchronous function named document_search that expects a string parameter called query.
#Why: Using async def makes the function compatible with asynchronous frameworks (like FastAPI, which is mentioned in the documents), allowing it to be awaited alongside other non-blocking tasks.

   words = set(query.lower().split())#Converts the search query to all lowercase letters, splits it by whitespace into a list of individual words, and converts that list into a set.
Why:.lower() ensures the search is case-insensitive.
#.split() breaks a multi-word phrase into separate searchable keywords.
#set() removes duplicate words and enables fast mathematical set operations on the next line.

   return [document for document in DOCUMENTS if words.intersection(document.lower().split())]#Uses a list comprehension to loop through every string in DOCUMENTS, splits each document into lowercase words, and checks if there is any overlap (intersection) with the query's words. It returns a list of all matching documents.
#Why: This provides concise, one-line way to filter the list and return any document that shares at least one word with the user's search query.



