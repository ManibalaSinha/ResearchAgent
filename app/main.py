from fastapi import FastAPI#imports fastapi class to create web appln instance
from app.api import research #access api routes
import logging #to record appln events and errors.
from fastapi import Request #app can inspect incoming HTTP request details(URL, HTTP method)
from fastapi.responses import JSONResponse#to return custom JSON formatted responses & specific HTTP status codes.

logging.basicConfig(level=logging.DEBUG)#configures logging system to capture all messages at debug level & higher,ensuring detailed o/p during development &troubleshooting. 
logger = logging.getLogger(__name__)#creates logger named after current module(app.main) so log entries clearly identify where they originated. 
app= FastAPI()# instantiates fastapi appln, which acts as central hub for all routes and middleware.
@app.exception_handler(Exception)#registers global catch all handler that intercepts any unhandled Exception raised anywhere in the app.
async def log_unhandled_exception(request: Request, exc: Exception):#defines async fn that automatically receives failed request & exc(error) that occurred. 
    logger.exception(
        "Unhandled error on %s %s",
        request.method,
        request.url.path,
        exc_info=exc,
    )#logs error message alongside HTTP method(request.method), endpoint path(request.url.path) & full stack trace(exc_info=exc)so developers can debug crash. 
    return JSONResponse(
        status_code=500,
        content={"detail": "Internal server error."},
    )#sends clean HTTP 500(Internal Server Error) response with generic JSON message to client, preventing raw stack traces or sensitive server details from leaking to users.
@app.get("/health")#maps HTTP GET requests made to /health to fn directly below it. 
def health():#defines lightweight health check endpoint 
   return {"status": "ok"}#returns simple JSON confirmation, deployment platforms & load balancers ping this to verify server is alive.
app.include_router(research.router,prefix="/research", tags=["Research"])#attaches all endpoints defined inside research.router to main app, automatically prepending /research to their urls & grouping them under research section in interactive api docs.
