# 🛒 AI Shopping Assistant

An AI-powered shopping assistant built with **LangChain, LangGraph, FastAPI, Streamlit, and SQLite**.

Discover products through natural language or images, compare ratings, apply filters, and place orders through an AI agent.

[![Python](https://img.shields.io/badge/Python-3.11-blue.svg)](https://www.python.org/)
[![FastAPI](https://img.shields.io/badge/FastAPI-REST%20API-009688.svg)](https://fastapi.tiangolo.com/)
[![Docker Hub](https://img.shields.io/badge/Docker%20Hub-Image-2496ED?logo=docker&logoColor=white)](https://hub.docker.com/r/nisar77/ai-shopping-assistant)
[![License](https://img.shields.io/badge/License-MIT-green.svg)](LICENSE)

## Live Demo

- [Hugging Face Space](https://huggingface.co/spaces/NisarZamani7/AI-Shopping-Assistant)
- [Demo Video](https://drive.google.com/file/d/1LdJpClOr5oLWlwQG4uxdfFFhlZMPCB86/view?usp=drive_link)
- [Docker Hub Image](https://hub.docker.com/r/nisar77/ai-shopping-assistant)
- [GitHub Actions](https://github.com/NisarAhmad7/AI-Shopping-Assistant/actions)

## Features

- Natural-language product search with price and organic filters.
- Image-based product discovery using a vision LLM.
- Customer ratings and review counts from SQLite.
- Agent-based order creation following user confirmation instructions.
- Streamlit chat interface with conversation history.
- FastAPI REST API with interactive Swagger documentation.
- Automated testing with Pytest and CI with GitHub Actions.
- Application logging and Docker deployment.

## System Architecture

```text
                  User
                    |
          +---------+---------+
          |                   |
      Streamlit            FastAPI
          |                   |
          +---------+---------+
                    |
          LangChain / LangGraph Agent
                    |
       +------------+------------+
       |            |            |
    Product       Rating       Image
     Search       Lookup      Analysis
       |            |            |
       +------------+------------+
                    |
            Order Confirmation
                    |
                 Checkout
                    |
              SQLite Database
           Products, Reviews, Orders
```

## Agent Tools

| Tool | Purpose |
|---|---|
| `search_products()` | Search products by keyword, price, and organic status. |
| `get_rating()` | Retrieve average ratings and review counts. |
| `describe_product_image()` | Extract product attributes using a vision model. |
| `checkout()` | Create an order in SQLite. |

## Technology Stack

| Category | Technologies |
|---|---|
| Language | Python 3.11 |
| AI Agent | LangChain, LangGraph |
| LLM Provider | Groq |
| Vision | Multimodal LLM |
| Backend | FastAPI, Uvicorn, Pydantic |
| Frontend | Streamlit |
| Database | SQLite |
| Testing | Pytest |
| Deployment | Docker Hub, Hugging Face Spaces |
| CI | GitHub Actions |
| Logging | Python Logging |

## Project Structure

```text
AI-Shopping-Assistant/
├── api/
│   ├── main.py
│   ├── routes.py
│   └── schemas.py
├── src/
│   ├── shopping_agent.py
│   └── reviews_api.py
├── tests/
│   └── test_*.py
├── assets/
│   ├── api-docs.png
│   ├── api-response.png
│   ├── pytest-results.png
│   └── product-image.png
├── reports/
│   └── quality-report.md
├── .github/
│   └── workflows/
│       └── ci.yml
├── app.py
├── store.db
├── Dockerfile
├── requirements.txt
├── .env.example
├── .gitignore
├── LICENSE
└── README.md
```

## Product Image Search

Upload a product image to extract its attributes and search for similar products in the store.

![Product image search](images/product-image.png)

## FastAPI REST API

| Method | Endpoint | Description |
|---|---|---|
| GET | `/` | API welcome message |
| GET | `/health` | Check API health |
| GET | `/products` | Retrieve available products |
| POST | `/chat` | Send a message to the AI agent |
| GET | `/docs` | Open Swagger UI |

Start the API:

```bash
python -m uvicorn api.main:app --reload
```

Open [Swagger UI](http://127.0.0.1:8000/docs).

![Swagger UI](images/api-docs.png)

### Example Chat Request

`POST /chat`

```json
{
  "message": "Find organic honey under $20",
  "messages": []
}
```

Example response:

```json
{
  "response": "Here are the matching products..."
}
```

![API response](images/api-response.png)

## Automated Testing

Pytest tests product search using an isolated temporary SQLite database.

- Keyword search.
- Maximum price filtering.
- Organic product filtering.
- Combined filters.
- Empty search results.

Run the tests:

```bash
python -m pytest -v
```

![Pytest results](images/pytest-results.png)

## GitHub Actions

The CI workflow automates test execution on GitHub Actions.
![GitHub Actions run](images/github-actions.png) -->

[View workflow runs](https://github.com/NisarAhmad7/AI-Shopping-Assistant/actions)

## Engineering Report

[View the engineering and test report](reports/report.md) for testing, API verification, logging, deployment, and planned improvements.

## Application Logging

The Streamlit application writes logs to `all_log.log` with timestamps, severity levels, module names, and messages.

Events include product searches, image analysis, agent execution, rating retrieval, order creation, and errors.

Example:

```text
2026-12-27 10:00:00 | INFO | __main__ | AI Shopping Assistant application started.
```

## Docker Deployment
![Docker Hub repository](images/dockerhub.png) -->

### Option 1: Pull from Docker Hub

```bash
docker pull nisar77/ai-shopping-assistant:latest
```

Create a `.env` file with your Groq API key:

```env
GROQ_API_KEY=your_groq_api_key
```

Run the container:

```bash
docker run --env-file .env -p 8501:8501 nisar77/ai-shopping-assistant:latest
```

Open [http://localhost:8501](http://localhost:8501).

[View image on Docker Hub](https://hub.docker.com/r/nisar77/ai-shopping-assistant)

### Option 2: Build Locally

```bash
docker build -t ai-shopping-assistant .
docker run --env-file .env -p 8501:8501 ai-shopping-assistant
```

## Local Installation

```bash
git clone https://github.com/NisarAhmad7/AI-Shopping-Assistant.git
cd AI-Shopping-Assistant
python -m venv .venv
```

Activate the environment on Windows PowerShell:

```powershell
.venv\Scripts\Activate.ps1
```

On Linux or macOS:

```bash
source .venv/bin/activate
```

Install dependencies:

```bash
pip install -r requirements.txt
```

Create a `.env` file in the project root:

```env
GROQ_API_KEY=your_groq_api_key
```

Never commit API keys or `.env` to GitHub.

Run Streamlit:

```bash
streamlit run app.py
```

Or run the REST API:

```bash
python -m uvicorn api.main:app --reload
```

## Example Queries

- Find organic honey under $20.
- Show me products with a rating above 4.5.
- Find products similar to this uploaded image.
- Show me the rating for product ID 1.
- I would like to order the first product.

## Future Improvements

- User authentication and order history.
- Expanded API and agent testing.
- Payment gateway integration.
- Improved product recommendations.
- Production monitoring and log rotation.
- Enforce order confirmation in application code.

## License

This project is available under the MIT License.

## Author

Built by [Nisar Ahmad Zamani](https://github.com/NisarAhmad7).

If you find this project useful, consider giving it a star.