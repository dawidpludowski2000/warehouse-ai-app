#  Warehouse AI App

**Tech stack:** FastAPI · PostgreSQL · SQLAlchemy 2.0 (async) · Alembic · JWT · Pydantic v2 · OpenAI API · Docker · pytest

---

##  Overview

**Warehouse AI App** is a backend inventory management system built with **FastAPI**, designed to manage products, stock, and locations.  
It includes an **AI module** (OpenAI integration) allowing users to ask chatbot-style questions about warehouse data and generate monthly stock reports.

This project serves as a **production-ready backend** for portfolio purposes — showing knowledge of **SOLID architecture**, clean layering, async SQLAlchemy, and AI integration.

---

##  Features

✅ JWT authentication (login & register)  
✅ CRUD for products, categories, stock, and locations  
✅ AI assistant (`/ai/chat`) answering warehouse queries  
✅ Async PostgreSQL + SQLAlchemy 2.0 ORM  
✅ Alembic migrations  
✅ Unit & integration tests (`pytest`, `pytest-asyncio`)  
✅ Dockerized backend + database  
✅ DTOs & validation with Pydantic v2

---

##  AI Integration

Example prompt:

> **User:** “How many Laptops are in stock?”  
> **AI:** “There are 7 Laptops available in the warehouse at Location A.”

AI uses the `get_product_context()` function to analyze product data before generating an answer.

---

##  Tests

Run tests locally 

```bash
pytest -v
Example coverage:

6 passed in 3.4s
 Run with Docker
bash

docker compose up --build
Then open:
  http://localhost:8000/docs – interactive Swagger UI

 .env example
env

DATABASE_URL=postgresql+asyncpg://admin:admin123@db:5432/mydb
JWT_SECRET_KEY=supersecretkey
OPENAI_API_KEY=your-openai-key
 Architecture
bash

s