# AI Customer Support Automation

An AI-powered customer support automation system that uses Google's Gemini API to understand customer queries, generate contextual responses, and automate repetitive customer support workflows.

Built using Python, FastAPI, Pydantic AI, Google Gemini API, and Oracle Cloud Infrastructure.

## Project Overview

This project explores how Generative AI and Large Language Models (LLMs) can automate customer support operations.

The system processes incoming customer support emails, understands customer intent, retrieves relevant information from a knowledge base, and generates context-aware responses.

It also provides a fully functional administrative dashboard to monitor and manage customer support operations.

Google Gemini API powers the AI capabilities, while Oracle Cloud Infrastructure (Always Free) provides the cloud hosting environment.

## Key Features

- AI-powered customer query understanding and classification.
- Automated customer email processing.
- Context-aware response generation using Google Gemini API.
- Knowledge base integration for relevant information retrieval.
- Human escalation for queries requiring manual intervention.
- Database integration for storing customer interactions.
- Fully functional administrative dashboard.
- AI evaluation and testing resources.
- Cloud deployment using Oracle Cloud Infrastructure.

## Technology Stack

| Category | Technology |
|---|---|
| Programming Language | Python |
| Large Language Model | Google Gemini 3.5 |
| AI Framework | Pydantic AI |
| Backend Framework | FastAPI |
| Frontend | React |
| Database | Supabase / PostgreSQL |
| Email Integration | Gmail API |
| Authentication | OAuth 2.0 |
| Containerization | Docker |
| Cloud Infrastructure | Oracle Cloud Always Free |
| Testing | Pytest |
| Dependency Management | uv |

## System Workflow

1. Incoming customer emails are monitored and retrieved.
2. The backend processes incoming messages.
3. Gemini analyzes and classifies customer queries.
4. Relevant information is retrieved from the knowledge base.
5. The AI generates contextual customer support responses.
6. Queries requiring additional attention can be escalated to human support.
7. Customer interactions and processing information are stored in the database.
8. The administrative dashboard provides visibility into support operations.

## Project Structure

```text
ai-customer-support/
│
├── app/                 # Backend application
├── dashboard/           # Administrative dashboard
├── evals/               # AI evaluation resources
├── knowledge_base/      # Knowledge base
├── playground/          # AI experimentation
├── scripts/             # Utility scripts
├── supabase/            # Database configuration
├── tests/               # Test cases
│
├── Dockerfile
├── docker-compose.yml
├── pyproject.toml
├── .env.example
└── README.md
```

## Installation and Setup

### Prerequisites

- Python
- Node.js
- Docker and Docker Compose
- Google Gemini API key
- Gmail API credentials
- Supabase database credentials

### 1. Clone the Repository

```bash
git clone https://github.com/Sampreeth-AI/ai-customer-support.git

cd ai-customer-support
```

### 2. Install Dependencies

```bash
uv sync
```

### 3. Configure Environment Variables

Create your environment configuration file:

```bash
cp .env.example .env
```

Add the required API keys, database credentials, and configuration values to the `.env` file.

### 4. Run the Application

Follow the application-specific startup instructions and Docker configuration included in the repository.

## Cloud Deployment

The application is deployed using **Oracle Cloud Infrastructure (OCI) Always Free**.

This provides a cloud-based environment for hosting and running the customer support automation application.

## Learning Outcomes

Through this project, I gained practical experience in:

- Integrating Large Language Models using Google Gemini API.
- Building AI-powered applications using Pydantic AI.
- Developing backend services using Python and FastAPI.
- Integrating external APIs and OAuth authentication.
- Connecting AI applications with databases and knowledge bases.
- Developing automated customer support workflows.
- Working with Docker and containerized applications.
- Deploying applications using Oracle Cloud Infrastructure.
- Building and testing AI-powered application workflows.

## Future Enhancements

- Improve AI response accuracy and reliability.
- Enhance knowledge retrieval mechanisms.
- Expand AI evaluation capabilities.
- Improve human-in-the-loop workflows.
- Introduce advanced monitoring and analytics.

## Author

**Sampreeth Shetty**

Computer Science Engineer | Aspiring AI Engineer

GitHub: [Sampreeth-AI](https://github.com/Sampreeth-AI)

---

Built as a practical exploration of Generative AI, LLM integration, backend development, and cloud deployment.
