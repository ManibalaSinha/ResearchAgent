from sqlalchemy.ext.asyncio import AsyncSession, async_sessionmaker,create_async_engine#Imports asynchronous database tools from SQLAlchemy.
#Why: Allows your app to talk to the database without blocking other tasks (non-blocking I/O).

from app.core.config.settings import settings#Imports your project's configuration settings object.Why: Keeps sensitive data like database credentials out of the source code.

engine = create_async_engine(settings.DATABASE_URL, echo=True)#Creates the core database connection engine using your configured URL and enables SQL logging (echo=True).
#Why: Establishes the connection pool to the database and prints generated SQL queries to the console for easier debugging.

AsyncSessionLocal = async_sessionmaker(#Initializes a factory function that generates new database sessions.Why: Creates a reusable template so every request gets its own isolated database session.

    class_= AsyncSession,#Tells the factory to produce AsyncSession instances.Why: Ensures created sessions support async/await syntax.

    expire_on_commit=False,# Prevents SQLAlchemy from clearing object data from memory after a transaction is committed.
#Why: Essential in async apps so you can still read object attributes after await session.commit() without triggering hidden, blocking database queries.

    bind=engine,#Links the session factory to the engine created.Why: Directs all sessions created by this factory to use that specific database connection.

)

async def get_db():#Defines an asynchronous generator function.Why: Typically used as dependency(e.g via Depends(get_db) in FastAPI) to supply routes with a database session.

    async with AsyncSessionLocal() as session:#Opens new async database session using a context manager.Why: Guarantees session automatically closes when the block finishes, even if an error occurs.

        yield session#Hands the active session over to the caller and pauses execution until the caller finishes.Why: Lets API endpoint use the session for queries, then resumes Line 13 to clean up and close the connection afterward.
