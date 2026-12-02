# ResearchAgent

An AI-powered research agent built with Python, FastAPI, OpenAI, ChromaDB, and SQLAlchemy. The project provides a backend foundation for intelligent research workflows, API-based interactions, and persistent data management.

## Overview

ResearchAgent is a Python-based AI research application designed to provide an API-driven foundation for research-related tasks.

The application uses FastAPI for backend API development, OpenAI for AI-powered capabilities, ChromaDB for vector storage and semantic retrieval, and SQLAlchemy for relational database integration.

The project is structured to support modular development, asynchronous API execution, data persistence, and automated testing.

## Technology Stack

| Component | Technology |
| --- | --- |
| Programming Language | Python |
| Backend Framework | FastAPI |
| ASGI Server | Uvicorn |
| AI / LLM Integration | OpenAI |
| Vector Database | ChromaDB |
| ORM | SQLAlchemy |
| Relational Database Driver | Psycopg |
| Data Validation | Pydantic |
| Configuration Management | Pydantic Settings |
| Environment Management | python-dotenv |
| API Testing | HTTPX |
| Test Framework | Pytest |

## Features

- **AI Integration:** OpenAI integration for language-model-powered research capabilities.
- **REST API:** FastAPI-based backend endpoints.
- **Vector Database:** ChromaDB dependency for vector storage and semantic search.
- **Relational Database:** SQLAlchemy integration for relational data persistence.
- **Data Validation:** Pydantic models for request and response validation.
- **Configuration Management:** Environment-based application configuration.
- **Asynchronous Support:** Async-compatible API infrastructure.
- **Automated Testing:** Pytest-based testing infrastructure.
- **Modular Architecture:** Separation of API, database, configuration, and application components.

## Architecture

The application follows a backend-oriented architecture with separate responsibilities for API handling, business logic, AI integration, and data persistence.

### High-Level Architecture

text

```text
                  Client
                    |
                    v
             FastAPI Application
                    |
                    v
               API Layer
                    |
          +---------+---------+
          |                   |
          v                   v
     Health Check         Root Endpoint
          |                   |
          +---------+---------+
                    |
                    v
             Application Layer
                    |
          +---------+---------+
          |                   |
          v                   v
      OpenAI Service      Data Layer
          |                   |
          v             +-----+------+
      LLM Processing    |            |
                        v            v
                    SQLAlchemy   ChromaDB
                        |            |
                        v            v
                   Relational   Vector Storage
                   Database
```

### Architecture Components

#### 1\. API Layer

Built using FastAPI.

Responsibilities:

- Expose HTTP endpoints.
- Handle incoming API requests.
- Validate request data.
- Return structured API responses.
- Provide health-check functionality.

#### 2\. Application Layer

Contains the application-level logic and coordinates interactions between the API, AI services, and database components.

Responsibilities:

- Coordinate application operations.
- Manage service interactions.
- Handle research-related workflows.
- Process application requests.

#### 3\. AI Integration Layer

Uses the OpenAI Python SDK.

Responsibilities:

- Integrate with OpenAI models.
- Process language-model requests.
- Support AI-powered research functionality.

#### 4\. Relational Database Layer

Uses SQLAlchemy with PostgreSQL-compatible drivers.

Responsibilities:

- Manage relational database connectivity.
- Define and manage database models.
- Execute database operations.
- Support persistent application data.

#### 5\. Vector Database Layer

Uses ChromaDB.

Responsibilities:

- Support vector storage.
- Enable semantic retrieval.
- Provide infrastructure for embedding-based search.

## API Endpoints

The application currently exposes the following documented endpoints:

| Method | Endpoint | Description |
| --- | --- | --- |
| GET | `/` | Root endpoint |
| GET | `/health` | Application health check |

### Root Endpoint

http

```http
GET /
```

Provides the root application response.

### Health Check

http

```http
GET /health
```

Provides an endpoint for checking application health.

### Interactive API Documentation

FastAPI automatically provides interactive API documentation when the application is running.

- Swagger UI: `http://127.0.0.1:8000/docs`
- ReDoc: `http://127.0.0.1:8000/redoc`

## Prerequisites

Before installing the project, ensure you have:

- Python 3.10 or later.
- pip (Python package manager).
- Git.
- An OpenAI API key for OpenAI-powered functionality.
- PostgreSQL if using the PostgreSQL database configuration.

## Installation and Setup

### 1\. Clone the Repository

bash

```bash
git clone https://github.com/ManibalaSinha/ResearchAgent.git

cd ResearchAgent
```

### 2\. Create a Virtual Environment

bash

```bash
python -m venv .venv
```

### 3\. Activate the Virtual Environment

**macOS / Linux**

bash

```bash
source .venv/bin/activate
```

**Windows (Command Prompt)**

bash

```bash
.venv\Scripts\activate.bat
```

**Windows (PowerShell)**

powershell

```powershell
.venv\Scripts\Activate.ps1
```

### 4\. Upgrade pip

bash

```bash
python -m pip install --upgrade pip
```

### 5\. Install Dependencies

Install the core API dependencies:

bash

```bash
pip install fastapi uvicorn
```

Install all project dependencies:

bash

```bash
pip install -r requirements.txt
```

Install additional database dependencies if required:

bash

```bash
pip install sqlalchemy asyncpg
```

## Requirements

The project dependencies are maintained in `requirements.txt`.

text

```text
fastapi
uvicorn[standard]
pydantic
pydantic-settings
openai
chromadb
python-dotenv
pytest
sqlalchemy
psycopg[binary]
httpx
```

### Dependency Description

| Package | Purpose |
| --- | --- |
| fastapi | Backend REST API framework |
| uvicorn\[standard\] | ASGI application server |
| pydantic | Data validation and serialization |
| pydantic-settings | Application configuration |
| openai | OpenAI API integration |
| chromadb | Vector database |
| python-dotenv | Environment variable management |
| pytest | Automated testing |
| sqlalchemy | Relational database ORM |
| psycopg\[binary\] | PostgreSQL database connectivity |
| httpx | HTTP client and API testing |

**Note:** `asyncpg` is an additional PostgreSQL asynchronous driver installed separately when needed. It is not currently included in the provided requirements list.

## Environment Configuration

Create a `.env` file in the project root if the application requires environment-based configuration.

Example:

env

```env
OPENAI_API_KEY=your_openai_api_key

DATABASE_URL=postgresql+psycopg://username:password@localhost:5432/researchagent
```

For asynchronous PostgreSQL connections using asyncpg, the connection URL can use:

env

```env
DATABASE_URL=postgresql+asyncpg://username:password@localhost:5432/researchagent
```

Replace the example credentials with your actual configuration.

**Security:**

- Never commit your `.env` file.
- Do not expose API keys in source code.
- Keep database credentials private.
- Use environment variables for sensitive configuration.

## Running the Application

After installing dependencies and activating the virtual environment, start the FastAPI application:

bash

```bash
uvicorn app.main:app --reload
```

The application will be available at:

text

```text
http://127.0.0.1:8000
```

### Available URLs

| URL | Description |
| --- | --- |
| http://127.0.0.1:8000 | Application root |
| http://127.0.0.1:8000/health | Health check |
| http://127.0.0.1:8000/docs | Swagger API documentation |
| http://127.0.0.1:8000/redoc | ReDoc API documentation |

The `--reload` option enables automatic server restarts when source files change. It is intended for development.

## Running Tests

The project uses Pytest for automated testing.

### 1\. Install Testing Dependencies

bash

```bash
pip install pytest pytest-asyncio httpx
```

### 2\. Execute Tests

Run the complete test suite:

bash

```bash
pytest -v
```

### 3\. Run Tests with Detailed Output

bash

```bash
pytest -vv
```

### 4\. Run Tests with Coverage (Optional)

Install coverage support:

bash

```bash
pip install pytest-cov
```

Execute:

bash

```bash
pytest --cov=app -v
```

### Testing Stack

- **Pytest:** Test execution and assertions.
- **Pytest-asyncio:** Asynchronous test support.
- **HTTPX:** HTTP requests and API endpoint testing.

## Project Structure

The expected application entry point is `app.main:app`.

A logical organization of the backend is:

text

```text
ResearchAgent/
│
├── app/
│   ├── __init__.py
│   ├── main.py
│   │
│   ├── api/
│   │   └── endpoints/
│   │
│   ├── core/
│   │   └── config.py
│   │
│   ├── database/
│   │
│   ├── models/
│   │
│   ├── schemas/
│   │
│   ├── services/
│   │
│   └── agents/
│
├── tests/
│
├── .env
├── .gitignore
├── requirements.txt
└── README.md
```

This illustrates the intended separation of application responsibilities; actual directory names should reflect the implemented repository structure.

## Database Architecture

The project includes dependencies for relational and vector database functionality.

### Relational Database

**SQLAlchemy + PostgreSQL**

SQLAlchemy provides ORM capabilities for relational data management.

PostgreSQL connectivity is supported through:

- Psycopg: PostgreSQL database adapter.
- Asyncpg: Asynchronous PostgreSQL driver (optional).

### Vector Database

**ChromaDB**

ChromaDB provides vector database capabilities for:

- Vector storage.
- Embedding-based retrieval.
- Semantic similarity search.
- Research document retrieval infrastructure.

The relational and vector database layers serve different purposes and can be integrated into application workflows as needed.

## Development Workflow

A typical development workflow:

1. Clone the repository.
2. Create and activate a Python virtual environment.
3. Install project dependencies.
4. Configure environment variables.
5. Start the FastAPI development server.
6. Access the API through Swagger documentation.
7. Implement or modify application functionality.
8. Run automated tests using Pytest.

## Troubleshooting

### ModuleNotFoundError

Ensure the virtual environment is activated and dependencies are installed.

bash

```bash
pip install -r requirements.txt
```

### Uvicorn Command Not Found

Install Uvicorn:

bash

```bash
pip install uvicorn[standard]
```

### OpenAI API Authentication Error

Verify that `OPENAI_API_KEY` is configured correctly in your environment.

### Database Connection Error

Check:

- PostgreSQL service availability.
- Database credentials.
- Database name.
- Connection URL.
- Installed PostgreSQL driver.

### Pytest Cannot Find Tests

Ensure tests are located in the configured test directory and use Pytest-compatible filenames such as:

text

```text
test_example.py
```

## Future Enhancements

Potential areas for further development include:

- Research workflow orchestration.
- Document ingestion and processing.
- Embedding generation and semantic retrieval.
- Persistent conversation and research history.
- Advanced agent capabilities.
- Research result summarization.
- Source attribution and citation management.
- Expanded API endpoints.
- Database migrations.
- Comprehensive unit and integration testing.

## Contributing

Contributions and suggestions are welcome.

1. Fork the repository.
2. Create a feature branch.
3. Implement your changes.
4. Add or update automated tests.
5. Run the test suite.
6. Submit a pull request.

## Application execution flow
Uvicorn starts: Loads app.main:app.
main.py: Creates the FastAPI application and registers API routes.
core/config.py: Loads application settings and environment variables.
database/connection.py: Provides database connectivity.
API endpoints: Handles incoming requests such as / and /health.
Services: Executes application business logic.
Agents and AI services: Coordinate research operations and OpenAI integration when invoked.
Database layer: Uses SQLAlchemy and ChromaDB when required.
API response: Returns the result to the client.

## License

Please refer to the repository's LICENSE file for licensing information.

## Author

**Manibala Sinha**

GitHub: [ManibalaSinha](<https://github.com/ManibalaSinha>)
