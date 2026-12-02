from sqlalchemy import Integer, String, Text#Imports SQL data types(Integer, String, Text).Why: Defines exact type of data each database column can store (whole numbers, fixed-length text, or long unlimited text).

from sqlalchemy.orm import Mapped, mapped_column#Imports SQLAlchemy 2.0's modern type-annotated ORM tools.Why: Connects Python type hints (int, str) directly to database columns for better type checking and cleaner syntax.

from app.core.database.connection.base import Base# Imports the declarative Base class from your project's database setup.
#Why: Every model must inherit from Base so SQLAlchemy knows to register it as part of your database schema.

class ResearchResult(Base):#Declares a new Python class ResearchResult that inherits from Base.Why: Represents a single row in your database table as a Python object.

   __tablename__="research_results"#Sets exact name of the table in database.Why: Tells SQLAlchemy to store records from this class inside a table named research_results instead of guessing a name.

   id:Mapped[int]= mapped_column(Integer,primary_key = True,)#Creates an integer column named id marked as the primary key.
#Why: Uniquely identifies every single row in the table (and typically auto-increments by default).

   question:Mapped[str]= mapped_column(String(2000), nullable=False,)#Creates a required string column named question with a 2,000-character limit.
#Why: Stores the user's prompt or query; nullable=False prevents saving a record without a question.

   answer:Mapped[str]= mapped_column(Text, nullable=False,)#Creates a required Text column named answer.Why: Uses Text (unlimited length) instead of String because AI/research answers can be very long; nullable=False ensures an answer is always present.

   status:Mapped[str]= mapped_column(String(50), default="completed", nullable=False,)#Creates a required string column (up to 50 characters) that defaults to "completed".
#Why: Tracks the state of the research task (e.g., "pending", "failed", "completed") without requiring you to manually pass "completed" every time a finished result is saved.


