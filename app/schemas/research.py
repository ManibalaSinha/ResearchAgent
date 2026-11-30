from pydantic import BaseModel, Field#Imports Pydantic’s `BaseModel`, used as the base class for data schemas.Imports `Field` to add validation constraints and metadata to model fields.

class ResearchRequest(BaseModel):#Defines a Pydantic model named `ResearchRequest`.
- Instances represent an incoming research request.
- `BaseModel` automatically validates and parses input data.
   question: str = Field(min_length=3, max_length=200)#Defines a required `question` field containing a string.
- `min_length=3` requires at least 3 characters.
- `max_length=200` prohibits more than 200 characters.
- Omitting `question` or providing a non-string value may cause validation errors.
class ResearchResponse(BaseModel):#Defines a Pydantic model named `ResearchResponse`.
- Instances represent the research result returned by the API.
   id: int#Defines a required integer field containing the research record’s identifier.

   question: str#Defines a required string field containing the original or processed question.

   answer: str#Defines a required string field containing the research answer.

   status: str#
Defines a required string field describing the research status, such as `"completed"` or `"error
