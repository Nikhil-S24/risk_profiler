# AI-Powered Health Risk Profiler (Problem 6)

This project is a backend service developed using FastAPI that analyzes lifestyle survey responses to generate a structured health risk profile.

Project Setup
Create and Activate Virtual Environment:

Bash

# Navigate to the project directory
cd risk_profiler

# Create the environment
python -m venv env

# Activate the environment (Windows)
env\Scripts\activate
Install Dependencies:
A requirements.txt file is included. Install the necessary libraries with pip:

Bash

pip install -r requirements.txt
How to Run
Set the API Key:
An API key from an OpenAI-compatible service is required. Set it as an environment variable.

Bash

# On Windows
set AI_API_KEY=your_api_key_here
Start the Server:
Run the application using Uvicorn.

Bash

uvicorn main:app --reload
The service will be available at http://127.0.0.1:8000.

API Usage Example
You can test the endpoint using curl or Postman.

Endpoint: POST /profile

Body (JSON):

JSON

{
    "age": 42,
    "smoker": true,
    "exercise": "rarely",
    "diet": "high sugar"
}

Current Status & Known Issues
The FastAPI server, input validation guardrails, and all risk-profiling logic are fully functional. The connection to the external AI API is implemented correctly.

The API is currently returning an error due to an account activation/billing issue with the third-party provider (OpenAI), which is external to the code itself. The screenshot below shows a successful Postman test where the local logic works perfectly, but the AI recommendations fall back to the error message as designed.

Additionally, the confidence scoring shown in the example outputs has been deferred, as the current implementation uses a deterministic rules-based engine for risk classification. A confidence score would be implemented in a future version that utilizes a probabilistic AI model for this step.