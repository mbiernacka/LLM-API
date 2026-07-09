# LLM Text Analyzer API

A production-ready, Dockerized microservice for automated customer feedback analysis powered by FastAPI and OpenAI's GPT models.

## 🚀 Project Overview
This project bridges the gap between Data Science and Software Engineering. It provides a robust, production-grade REST API that accepts raw customer feedback text, runs it through an LLM with structured outputs, and returns strictly typed data containing sentiment analysis, key topics, and an automated professional response.

### Key Features
* **FastAPI Backend:** High-performance, asynchronous web framework.
* **Structured Data Validation:** Powered by `Pydantic` to enforce data contracts and prevent runtime errors.
* **GenAI Integration:** OpenAI API integration using advanced prompt engineering constraints for strictly formatted JSON responses.
* **Containerized Deployment:** Fully Dockerized architecture to ensure "it works on my machine" becomes "it works everywhere".

## 🛠️ Tech Stack
* **Language:** Python 3.11
* **Framework:** FastAPI / Uvicorn (ASGI Server)
* **Data Validation:** Pydantic v2
* **LLM Client:** OpenAI Python SDK
* **DevOps:** Docker

## 📦 How to Run (via Docker)

The beauty of this project is that you don't need Python installed on your system. You only need Docker.

1. Clone this repository to your local machine.
2. Create a `.env` file in the root directory and add your OpenAI Key:
   ```env
   OPENAI_API_KEY=your_actual_api_key_here
   ```
3. Build the Docker Image:
   ```bash
   docker build -t llm-api-image .
   ```
4. Run the Container:
   ```bash
   docker run -p 8000:8000 --env-file .env llm-api-image
   ```
5. Open your browser and navigate to `http://localhost:8000/docs` to interact with the live Swagger UI documentation.

---
Developed by [Milena Biernacka] - ML / Data Science Engineer Portfolio.