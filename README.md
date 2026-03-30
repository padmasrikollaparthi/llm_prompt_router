# LLM-Powered Prompt Router

## Project Overview
This project is an LLM-based Prompt Router that classifies user input into different intents and routes it to specialized prompts to generate appropriate responses.

The system uses OpenAI's language model to:
- Classify user intent
- Route the query to the correct domain expert prompt
- Generate a contextual response
- Log all interactions for analysis

---

## Features

- Intent Classification (code, data, writing, career, unclear)
- Prompt Routing using predefined expert prompts
- OpenAI API integration (latest SDK)
- CLI-based interaction
- Logging system using JSONL format
- Dockerized application for easy execution

---

## Tech Stack

- Python 3.11
- OpenAI API (GPT-3.5 Turbo)
- Docker and Docker Compose
- JSON / JSONL for logging

---

## Project Structure


llm_prompt_router/
│── app.py
│── prompts.py
│── utils.py
│── route_log.jsonl
│── requirements.txt
│── Dockerfile
│── docker-compose.yml
│── .env
│── .gitignore


---

## Setup Instructions

### 1. Clone the repository


git clone <your-repo-link>
cd llm_prompt_router


---

### 2. Create .env file


OPENAI_API_KEY=your_api_key_here
MOCK_MODE=false


---

### 3. Run using Docker


docker-compose build
docker-compose run -it --rm prompt-router


---

### 4. Run locally (optional)


pip install -r requirements.txt
python app.py


---

## Usage

After running, the CLI will start:


LLM Prompt Router CLI started. Type your messages below:
User:


Example:


User: How do I sort a list in Python?
AI: <response based on code intent>


---

## Logging

All interactions are stored in:


route_log.jsonl


Each entry contains:
- intent
- confidence
- user message
- final response

---

## Known Issue

If you encounter the error:


Error code: 429 - insufficient_quota


This means the OpenAI API key has no available quota.

### Solution:
- Use a valid API key with active billing
- OR enable mock mode:


MOCK_MODE=true


---

## What I Learned

- Integration of OpenAI API using the latest SDK
- Prompt engineering and intent classification
- Modular Python application design
- Docker-based deployment
- Logging and debugging API errors

---

## Future Improvements

- Add web interface (Flask or React)
- Add more intent categories
- Implement caching to reduce API usage
- Add authentication system

---