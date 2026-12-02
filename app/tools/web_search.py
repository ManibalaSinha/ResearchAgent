import os# Imports the standard os module.Why: os is needed to access environment variables (like API key). 

from tavily import TavilyClient#Imports the TavilyClient class from the Tavily Python SDK.Why: This provides a simple interface to interact with Tavily's search engine API without having to write raw HTTP requests manually.

class WebSearchError(Exception):#Defines a custom exception class named WebSearchError that inherits from Python's built-in Exception class.
#Why: Creating a custom error makes it easier for other parts of your application to specifically catch and handle failures coming from this web search tool.

    pass
async def web_search(query: str):#Declares asynchronous function named web_search that expects a string parameter called query.
#Why: Using async allows the function to run asynchronously within async framework (common in AI agents), while : str acts as a type hint for code clarity.

    try:#Starts a try block for error handling.Why: Any errors that happen inside this block (such as missing keys or network failures) will be caught gracefully instead of crashing the program unexpectedly.

        api_key = os.getenv("TAVILY_API_KEY")#Retrieves the value of the TAVILY_API_KEY environment variable from your system.
#Why: Storing API keys in environment variables keeps sensitive credentials out of your source code for security.

        if not api_key:#Checks if api_key is empty or None, and triggers your custom WebSearchError if it is.Why: Fails fast with a clear, descriptive error message so you immediately know the configuration is missing before attempting an API call.

            raise WebSearchError("TAVILY_API_KEY is not set")
        client = TavilyClient(api_key=api_key)#Creates an instance of the TavilyClient authenticated with your retrieved API key.
#Why: Initializes the client object needed to send search requests to Tavily.

        response = client.search(query=query, max_results=5)#Calls the .search() method on the client, passing in your search query and capping the output at 5 results.
#Why: Executes the actual web search and stores the returned dictionary response.

        return response.get("results", [])#Safely extracts value associated with "results" key from response dictionary, defaulting to empty list [] if the key isn't found.
#Why: Prevents a KeyError crash if the API returns an unexpected format and ensures the function always returns a clean list of results.

    except Exception as e:
        raise WebSearchError(f"Web search failed: {e}") from e#Catches any exception raised inside the try block and re-raises it wrapped inside your custom WebSearchError, preserving the original error traceback (from e).
#Why: Standardizes all possible errors (network issues, invalid API keys, rate limits) into a single predictable exception type while keeping the underlying error details for debugging.

        
