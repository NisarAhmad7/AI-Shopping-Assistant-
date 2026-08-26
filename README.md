# 🛒 AI Shopping Assistant

An intelligent AI-powered Shopping Assistant built with **LangGraph**, **LangChain**, and **LLMs**. The assistant helps users discover products, search by natural language, analyze uploaded product images, retrieve customer ratings, and place orders through a tool-based agent workflow backed by a SQLite product database.
## Deploy with HuggingFace Space
```bash
https://huggingface.co/spaces/NisarZamani7/AI-Shopping-Assistant
```

## Architecture

```
                        User
                          │
                          ▼
                 LangGraph AI Agent
                          │
          ┌───────────────┼────────────────┐
          │               │                │
          ▼               ▼                ▼
  search_products()  get_rating()   describe_product_image()
          │               │                │
          │               │          Vision LLM
          │               │                │
          └───────────────┼────────────────┘
                          │
                          ▼
                   checkout()
                          │
                          ▼
                    SQLite Database
             ┌─────────┬──────────┬──────────┐
             │Products │ Reviews  │ Orders   │
             └─────────┴──────────┴──────────┘
```

## Features

-  AI-powered shopping assistant
-  Natural language product search
-  Filter products by maximum price
-  Organic product filtering
-  Customer rating retrieval
-  One-click order placement
-  Product image understanding using a Vision LLM
-  SQLite database for products, reviews, and orders
-  LangChain Tool Calling
-  LangGraph Agent workflow

---

## Technologies Used

- Python 3.11
- LangGraph
- LangChain
- LangChain Core
- LangChain Community
- LangChain OpenAI / Groq
- SQLite
- OpenAI Vision (or compatible Vision LLM)
- Pillow
- Python Dotenv

---

## Project Structure

```
Shopping-Assistant/
│
├── app.py                 # Streamlit user interface
├── main.py                # CLI entry point
├── graph.py               # LangGraph workflow
├── tools.py               # AI tools
├── database.py            # Creates and seeds the SQLite database
├── reviews.py             # Rating API
├── prompts.py             # System prompts
├── store.db               # SQLite database (generated automatically)
├── Dockerfile
├── requirements.txt
├── .gitignore
├── .env
└── README.md
```

---

## Database Schema

The application uses a SQLite database consisting of three tables.

### Products

Stores all available products.

| Column | Description |
|---------|-------------|
| id | Product ID |
| name | Product name |
| category | Product category |
| price | Product price |
| description | Product description |
| is_organic | Organic indicator |

---

### Reviews

Stores customer reviews and ratings.

| Column | Description |
|---------|-------------|
| id | Review ID |
| product_id | Product reference |
| rating | Rating score |
| reviewer_name | Customer name |
| review_text | Customer review |

---

### Orders

Stores successful purchases.

| Column | Description |
|---------|-------------|
| id | Order ID |
| product_id | Purchased product |
| product_name | Product name |
| price | Purchase price |
| ordered_at | Order timestamp |

---

## AI Tools

The Shopping Assistant is powered by four LangChain tools.

###  search_products()

Searches products using:

- Product name
- Description
- Category

Optional filters:

- Maximum price
- Organic products only

---

###  get_rating()

Returns:

- Average rating
- Number of reviews

for a selected product.

---

###  checkout()

Creates a new order and stores it inside the database.

Returns:

- Order ID
- Product name
- Price
- Delivery confirmation

---

###  describe_product_image()

Uses a Vision LLM to analyze an uploaded product image and extract:

- Product type
- Search keyword
- Organic status
- Product description

The extracted information is then used directly by the search tool.

---

## Installation

Clone the repository.

```bash
git clone https://github.com/NisarAhmad7/AI-Shopping-Assistant.git

cd AI-Shopping-Assistant
```

Install dependencies.

```bash
pip install -r requirements.txt
```

---

## Environment Variables

Create a `.env` file.

```
OPENAI_API_KEY=your_api_key

GROQ_API_KEY=your_groq_key
```

---

## Initialize the Database

Run once.

```bash
python database.py
```

This automatically creates

- Products table
- Reviews table
- Orders table

and inserts sample products and reviews.

---

## Running the Application

### Streamlit UI

```bash
streamlit run app.py
```

---

### Command Line

```bash
python main.py
```

---
## Demo Link:
https://drive.google.com/file/d/1LdJpClOr5oLWlwQG4uxdfFFhlZMPCB86/view?usp=sharing
## Example Questions

Try asking:

- Show me organic honey under $20
- Recommend healthy snacks
- Which coffee has the highest rating?
- Find organic olive oil
- Buy product 7
- Analyze this uploaded product image

---

## Docker

Build

```bash
docker build -t ai-shopping-assistant .
```

Run

```bash
docker run -p 8501:8501 ai-shopping-assistant
```

---

## Future Improvements

- User authentication
- Shopping cart
- Recommendation engine
- Semantic product search using vector databases
- RAG over product manuals
- Multi-language support
- Payment gateway integration
- Inventory management
- Order tracking

---

## License

This project is intended for educational purposes and AI application development.
