
import os#Imports Python's built-in operating system module.Why: Allows the script to interact with the system, specifically to read environment variables (like API keys).
from dotenv import load_dotenv#Imports the load_dotenv function from the python-dotenv library.Why: Enables loading secret keys from a local .env file so you don't hardcode sensitive credentials directly into your code.
from openai import AsyncOpenAI#Imports the asynchronous client class from the official OpenAI Python SDK.Why: Allows making non-blocking API calls to AI models, meaning program can handle other tasks while waiting for the AI to respond.

# Load environment variables first
load_dotenv(override=True)#Executes the function to read the .env file and load its variables into the environment.Why: override=True ensures that values in the .env file take priority over any pre-existing system environment variables with the same name.

HF_TOKEN = os.getenv("HF_A_TOKEN")#Retrieves the value of HF_A_TOKEN from the environment and stores it in HF_TOKEN.Why: Securely fetches your Hugging Face authentication token.

client = AsyncOpenAI(base_url="https://router.huggingface.co/v1", api_key=HF_TOKEN)#Initializes the API client using Hugging Face's router URL and your token.
#Why: Redirects the OpenAI SDK to send requests to Hugging Face's inference servers instead of OpenAI's servers, while keeping the same familiar code structure.

MODEL = os.getenv("HF_MODEL", "openai/gpt-oss-20b:fastest")# Checks the environment for a custom HF_MODEL setting; if none is found, it defaults to "openai/gpt-oss-20b:fastest".
#Why: Makes it easy to swap AI models later via configuration without modifying the Python code itself.

if not HF_TOKEN:
    raise RuntimeError("HF_TOKEN is not configured")#Checks if HF_TOKEN is empty or None, and crashes the program with a clear error message if it is.
#Why: "Fails fast" so you immediately know the API key is missing rather than getting a confusing authentication error later when calling the API.

async def generate_research_plan(
    question: str, context: str = "") -> str:#Defines an asynchronous function taking a required question(text) and an optional context(defaulting to an empty string),promising to return a string(-> str).
#Why: Organizes the prompt-building and API-calling logic into a reusable, non-blocking function with clear type hints.

    prompt = f"""
    You are an expert AI research assistant.

    Research question:
    {question}

    Additional context:
    {context or "No additional context provided."}

    Create a structured research plan containing:

    1. Research objective
    2. Key research questions
    3. Important subtopics
    4. Search keywords
    5. Research methodology
    6. Expected findings
    7. Potential limitations

    Do not invent research findings or sources.
    Clearly distinguish hypotheses from verified facts.
    """#Uses a multi-line f-string to construct the instructions sent to the AI, dynamically injecting {question} and {context} (or fallback text "No additional context provided." if context is empty).
#Why: Gives the AI a clear persona ("expert AI research assistant"), supplies the user's input, and enforces a strict 7-point outline so the output is predictable and well-structured.

    response = await client.chat.completions.create(#Sends asynchronous request to AI model's chat completion endpoint & saves returned object in response.
#Why: await prevents program from freezing while waiting for the AI server to generate the text over the network.
        model=MODEL,#Passes the specific AI model name(stored in the variable MODEL) to use for the request.Why: Tells the API which engine (e.g., gpt-4o, gpt-4o-mini) should process the prompt.
        messages=[ # Defines the conversation history as a list of dictionaries with role and content keys:
            {
                "role": "system",
                "content": "You are a professional research planning assistant."#Sets the AI's behavior to "You are a professional research planning assistant."
            },
            {
                "role": "user",
                "content": prompt
            }#Feeds the actual instructions stored in the prompt variable defined earlier line.
#Why: Separating system and user roles helps the model follow formatting and persona rules more reliably than putting everything into one block of text.
        ],
        temperature=0.3#Sets the sampling randomness on a scale from 0 to 2.Why: A low value like 0.3 makes the output focused, structured, and deterministic, which is ideal for a research plan where you want minimal hallucination or creative drift.
    )

    return response.choices[0].message.content or ""#Extracts the text string from the first generated response (choices[0]) and returns it, falling back to an empty string ("") if the content is None.
#Why: The API returns a large metadata object; this isolates just the readable text and prevents a NoneType error downstream if the response comes back empty.

