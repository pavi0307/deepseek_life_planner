# DeepSeek R1 – Life Planner & Decision Assistant
AI solution that generates structured, personalized action plans using the DeepSeek R1 model via OpenRouter.

## Overview
DeepSeek R1 – Life Planner & Decision Assistant is an AI-powered planning application that helps users create structured life plans, timelines, study strategies, fitness plans, and decision-support guidance. The system uses the DeepSeek R1 large language model hosted on OpenRouter and integrates it through a FastAPI backend and a Streamlit-based frontend.

This project demonstrates the implementation of a fully functional AI solution using a modern model-serving platform, clean API design, and a responsive web interface.

## Features
- Generate customized life plans based on user goals.
- Optional chain-of-thought reasoning mode.
- Timeline and milestone structuring.
- Risk assessment and solution suggestions.
- FastAPI backend with model inference routing.
- Streamlit frontend with clean and minimal UI.
- Integration with OpenRouter’s OpenAI-compatible endpoints.
- Free-tier model usage for development and demonstration.

## Architecture

```
Streamlit (Frontend)
        |
        v
FastAPI Backend  ---> OpenRouter API ---> DeepSeek R1 Model
        |
        v
Structured AI Response
```

## Tech Stack

**Backend**
- Python
- FastAPI
- OpenRouter API
- Uvicorn

**Frontend**
- Streamlit
- Requests

**Other Tools**
- dotenv for environment management
- HTTP-based OpenAI-compatible inference endpoint

## Project Structure

```
deepseek_life_planner/
│
├── backend/
│   ├── main.py
│   ├── deepseek_client.py
│   ├── requirements.txt
│   ├── .env
│
├── frontend/
│   ├── app.py
│   ├── requirements.txt
│
└── README.md
```

## Setup Instructions

### 1. Clone the repository
```
git clone <repo-url>
cd deepseek_life_planner
```

### 2. Create an OpenRouter API Key
1. Visit: https://openrouter.ai/settings/keys  
2. Create a new API key  
3. Copy the key  

### 3. Configure Environment Variables
Create a file at `backend/.env`:

```
OPENROUTER_API_KEY=your_api_key_here
```

### 4. Install Backend Dependencies
```
cd backend
pip install -r requirements.txt
```

### 5. Start Backend Server
```
uvicorn main:app --reload --port 8000
```

### 6. Install Frontend Dependencies
```
cd ../frontend
pip install -r requirements.txt
```

### 7. Start Frontend
```
streamlit run app.py
```

The UI will open at:
```
http://localhost:8501
```

## API Reference

### POST `/plan`
Generates a structured plan using DeepSeek R1.

**Request Body**
```json
{
  "task": "string",
  "deadline": "string or null",
  "reasoning": false
}
```

**Response Example**
```json
{
  "plan": {
    "response": "Generated structured plan text..."
  }
}
```

## deepseek_client.py (Model Inference)

The backend communicates with OpenRouter through their OpenAI-compatible endpoint:

Model used:
```
deepseek/deepseek-r1
```

Request structure:
- System prompt  
- User task  
- Optional reasoning switch  

Response:
- Structured plan with milestones, timelines, risks, and summaries.

## Why OpenRouter
- Supports DeepSeek R1 with free-tier access.
- Stable OpenAI-compatible API.
- No credit card or top-up required for development usage.
- Lower risk of deprecation compared to individual hosting providers.

## Use Cases
- Study planning
- Fitness and habit-building plans
- Career roadmaps
- Personal development frameworks
- Productivity and time management
- Decision support for personal or professional goals

## Future Improvements
- Add multiple plan templates (study, fitness, career)
- Export plan to PDF or Notion
- Add history and saved plans
- Add user authentication
- Add task tracking and reminders
- Deploy to cloud platforms (Render, Railway, Hugging Face Spaces)

## License
This project is for educational and demonstration purposes.  
Usage of the DeepSeek model must follow DeepSeek and OpenRouter policies.
----

#Demovideo 
[LINK](https://www.loom.com/share/418db73dbc5d4c7fa9bc6112deeba4bd)