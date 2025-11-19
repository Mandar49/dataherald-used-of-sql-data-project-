# DB-INTELLIGENCE-ENTERPRISE-v1 Deployment Guide

This document provides instructions for deploying and using the DB-INTELLIGENCE-ENTERPRISE-v1 system.

## 1. Environment Setup

The application is containerized using Docker. Ensure you have Docker and Docker Compose installed on your system.

### Environment Variables

The system is configured using environment variables. Create a `.env` file in the root of the project directory. You can use the `.env.example` file as a template.

The following variables are **mandatory**:

*   `ENCRYPT_KEY`: A secret key for encrypting database connection credentials. You can generate one using the following Python snippet:
    ```python
    from cryptography.fernet import Fernet
    print(Fernet.generate_key().decode())
    ```

## 2. Running the Application

Once your `.env` file is configured, you can start the application using Docker Compose:

```bash
docker-compose up --build
```

This will build the Docker image and start the FastAPI web server. The API will be accessible at `http://localhost:8000`.

## 3. Using the Intelligence API

The new business intelligence pipeline is exposed via a new, non-breaking endpoint.

### Endpoint

`POST /api/v2/intelligence-query`

### Request Body

The request body should be a JSON object with the following fields:

*   `question` (string, required): The natural language question you want to ask.
*   `db_connection_id` (string, required): The ID of the database connection you want to query against.

### Example Request

```bash
curl -X 'POST' \
  'http://localhost:8000/api/v2/intelligence-query' \
  -H 'accept: application/json' \
  -H 'Content-Type: application/json' \
  -d '{
        "question": "Show me the top 5 products by sales and explain why they are performing well",
        "db_connection_id": "your_db_connection_id"
    }'
```

### Response Format

The API will return a single string with the analysis formatted in the following structure:

```
────────────────────────────────────────
🔍 SQL RESULT
────────────────────────────────────────
<Table OR “No matching data found”>

────────────────────────────────────────
📊 BUSINESS INSIGHT
────────────────────────────────────────
• Interpretation of what results MEAN...

────────────────────────────────────────
🧩 STRATEGIC RECOMMENDATIONS
────────────────────────────────────────
• Actionable, expert-level guidance...

────────────────────────────────────────
🛡️ RISK & OPPORTUNITY SCAN
────────────────────────────────────────
• Detection of anomalies, trends, etc...

────────────────────────────────────────
📥 SQL QUERY EXECUTED
────────────────────────────────────────
<The final SQL query executed>
```

## 4. Known Issues

*   **Unresolved Dependency Conflicts:** The application is currently unstable due to unresolved dependency conflicts. The provided list of compatible versions for `langchain`, `langchain-core`, and `langchain-community` is not internally consistent, which prevents the installation of a stable environment.
*   **Failing Test Suite:** As a result of the dependency conflicts, the test suite is currently failing. The application should not be considered stable until these issues are resolved and all tests pass.
