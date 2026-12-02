from sqlalchemy.orm import declarative_base#Imports the factory function used to define database tables as Python classes.

#Base automatically tracks all database tables and columns attached to it in a single registry (Base.metadata), making it easy to create or migrate the entire database schema at once.
Base = declarative_base()#Generates a central Base class. Every database model you create later will inherit from this Base.Placing Base in a separate, lightweight file (app/core/database/connection/base.py) allows multiple model files to import Base without accidentally importing each other or triggering database connection logic prematurely.


