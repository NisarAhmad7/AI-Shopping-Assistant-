# AI Shopping Assistant — Engineering Report

## 1. Project Overview

The AI Shopping Assistant uses LangChain, LangGraph, Groq, FastAPI,
Streamlit, and SQLite to support product discovery, image-based search,
rating lookup, and order creation.

## 2. Implemented Features

- Natural-language product search with price and organic filters.
- Image analysis to extract product attributes and search keywords.
- Rating lookup with average scores and review counts.
- Order creation through an agent tool.
- Streamlit chat interface and FastAPI REST endpoints.
- Application logging and Docker support.

## 3. Automated Testing

The product-search tests use a temporary SQLite database, separate
from the main store database.

| Test case | Expected behavior |
|---|---|
| Keyword search | Return matching products |
| Maximum price | Exclude products above the limit |
| Organic filter | Return only organic products |
| Combined filters | Apply both price and organic constraints |
| No matches | Return an empty list |

Run the tests from the project root:

```bash
python -m pytest -v
```

Record the latest run date, passed/failed counts, and any failures here
after running the suite.

![Pytest results](../images/pytest-results.png)

## 4. API Verification

Start the API:

```bash
python -m uvicorn api.main:app --reload
```

| Method | Endpoint | Expected behavior |
|---|---|---|
| GET | `/` | Return a welcome message |
| GET | `/health` | Return health status |
| GET | `/products` | Return stored products |
| POST | `/chat` | Return an agent response |

Swagger UI: http://127.0.0.1:8000/docs

![Swagger documentation](../images/api-docs.png)

![Example API response](../images/api-response.png)

## 5. Logging

The Streamlit entry point writes logs to `all_log.log` at INFO level.
The format includes timestamps, severity, module name, and message.

Events include product searches, image analysis, agent execution,
order creation, and exceptions. Avoid committing logs containing
user data or API credentials.

## 6. CI and Docker

- GitHub Actions: [View workflow runs](https://github.com/NisarAhmad7/AI-Shopping-Assistant/actions)
- Docker: Build and run the application using the commands in the README.

Record the workflow run URL and Docker image tag after verifying
the latest build. Add the Docker Hub link once the image is published.

## 7. Next Improvements

- Add API tests with a mocked agent and temporary database.
- Enforce explicit order confirmation in application code, not only
  in the agent prompt.
- Clean up temporary image files after processing.
- Add log rotation and avoid exposing internal errors in API responses.