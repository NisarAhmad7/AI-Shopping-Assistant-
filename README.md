# AI Shopping Assistant

An intelligent AI-powered shopping assistant built with LangGraph, LangChain, and Large Language Models (LLMs).

The assistant helps users discover products, search using natural language, analyze product images, retrieve customer reviews, and place orders through an AI agent workflow backed by SQLite.

## Live Demo

- **Hugging Face Space:** https://huggingface.co/spaces/NisarZamani7/AI-Shopping-Assistant
- **GitHub Repository:** https://github.com/NisarAhmad7/AI-Shopping-Assistant
- **Demo Video:** https://drive.google.com/file/d/1LdJpClOr5oLWlwQG4uxdfFFhlZMPCB86/view?usp=sharing

---

## Features

- AI-powered shopping assistant using LangGraph and LangChain.
- Natural language product search.
- Product information retrieval from an SQLite database.
- Customer review and rating retrieval.
- Product image analysis using a Vision LLM.
- Order processing through agent tools.
- Streamlit user interface.
- Command-line interface.
- REST API built with FastAPI.
- Interactive API documentation using Swagger UI.
- Automated tests using Pytest.

---

## Architecture

The application uses a LangGraph agent to understand user requests and select the appropriate tools.

```text
                 User
                   |
                   v
          LangGraph AI Agent
                   |
          +--------+---------+
          |        |         |
          v        v         v
     Search     Get Rating  Image Analysis
     Products   Reviews     Vision LLM
          |        |         |
          +--------+---------+
                   |
                   v
                Checkout
                   |
                   v
              SQLite Database
          (Products, Reviews, Orders)
```

---

## Technologies Used

- Python 3.11
- LangGraph
- LangChain
- LangChain Core
- LangChain Community
- LangChain OpenAI
- Groq
- FastAPI
- Uvicorn
- SQLite
- OpenAI Vision / Compatible Vision LLM
- Pillow
- Streamlit
- Pytest
- Python Dotenv
- Docker

---

## Project Structure

```text
AI-Shopping-Assistant/
│
├── api/
│   └── main.py
│
├── tests/
│   └── test_*.py
│
├── assets/
│   ├── api-docs.png
│   ├── api-response.png
│   ├── pytest-results.png
│   └── product-image.png
│
├── app.py
├── main.py
├── graph.py
├── tools.py
├── database.py
├── reviews.py
├── prompts.py
│
├── store.db
├── Dockerfile
├── requirements.txt
├── .gitignore
├── .env
└── README.md
```

---

## AI Agent Tools

The LangGraph agent uses different tools to handle shopping-related tasks.

| Tool | Description |
|---|---|
| `search_products()` | Searches for products in the database. |
| `get_rating()` | Retrieves customer ratings and reviews. |
| `describe_product_image()` | Analyzes uploaded product images using a Vision LLM. |
| `checkout()` | Processes customer orders. |

---

## Product Image Analysis

The assistant can analyze uploaded product images using a Vision LLM to understand and describe products.

![Product Image Analysis](assets/product-image.png)

---

## FastAPI REST API

The project includes a REST API built with FastAPI, allowing other applications to interact with the AI Shopping Assistant.

### API Features

- Product retrieval.
- AI-powered chat endpoint.
- Health check endpoint.
- Interactive Swagger API documentation.
- Request validation using Pydantic.
- Automated API and function testing.

### Available Endpoints

| Method | Endpoint | Description |
|---|---|---|
| GET | `/` | API welcome message. |
| GET | `/health` | Checks API health. |
| GET | `/products` | Retrieves available products. |
| POST | `/chat` | Sends a message to the AI assistant. |

### API Documentation

FastAPI automatically generates interactive API documentation using Swagger UI.

Local documentation:

```text
http://127.0.0.1:8000/docs
```

![FastAPI Swagger UI](images/api_image.png)

### API Response

![FastAPI API Response](images/api_image_2.png)

### Example Chat Request

**POST `/chat`**

Request:

```json
{
  "message": "Find me a laptop",
  "messages": []
}
```

Example response structure:

```json
{
  "response": "AI assistant response"
}
```

---

## Automated Testing

The project includes automated tests using Pytest to check application functions and API behavior.

### Run Tests

Install Pytest:

```bash
pip install pytest
```

Run all tests:

```bash
python -m pytest
```

Run tests with detailed output:

```bash
python -m pytest -v
```

### Test Results

![Pytest Test Results](images/test.png)

---

## Installation

### 1. Clone the Repository

```bash
git clone https://github.com/NisarAhmad7/AI-Shopping-Assistant.git
```

### 2. Navigate to the Project

```bash
cd AI-Shopping-Assistant
```

### 3. Create a Virtual Environment

```bash
python -m venv .venv
```

### 4. Activate the Virtual Environment

Windows PowerShell:

```powershell
.venv\Scripts\Activate.ps1
```

### 5. Install Dependencies

```bash
pip install -r requirements.txt
```

---

## Environment Variables

Create a `.env` file in the project root and configure your API keys:

```env
OPENAI_API_KEY=your_openai_api_key
GROQ_API_KEY=your_groq_api_key
```

Use the API keys required by your configured LLM and Vision models.

---

## Database Setup

Initialize the SQLite database:

```bash
python database.py
```

The database is used to store product information, customer reviews, and orders.

---

## Running the Application

### Streamlit Interface

```bash
streamlit run app.py
```

### Command-Line Interface

```bash
python main.py
```

### FastAPI Server

Start the API server:

```bash
python -m uvicorn api.main:app --reload
```

Open the interactive API documentation:

```text
http://127.0.0.1:8000/docs
```

---

## Docker

Build the Docker image:

```bash
docker build -t ai-shopping-assistant .
```

Run the Streamlit application:

```bash
docker run -p 8501:8501 ai-shopping-assistant
```

Open the application:

```text
http://localhost:8501
```

---

## Example Questions

- Find me a laptop under $1,000.
- Show me the available smartphones.
- What are the ratings for this product?
- Analyze this uploaded product image.
- I want to purchase this product.

---

## Future Improvements

- Add user authentication.
- Improve product recommendation capabilities.
- Add payment gateway integration.
- Expand automated test coverage.
- Improve API deployment and monitoring.
- Add more advanced multi-agent workflows.

---

## License

This project is open-source and available under the MIT License.