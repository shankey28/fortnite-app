# Fortnite AI Chatbot

A serverless, containerized chat application deployed on Google Cloud that answers questions about the game Fortnite using Google's Gemini AI.

![Screenshot of the App](<REPLACE_WITH_LINK_TO_YOUR_SCREENSHOT.png>)

## Description

This project is a simple web-based chatbot with a custom Fortnite-themed UI. Users can ask any question related to Fortnite, and the backend will use the Gemini Pro model to generate a helpful, concise answer. The chat history is stored in Google Firestore.

The entire application is designed to be cost-effective, leveraging the generous free tiers of Google Cloud's serverless products.

## Features

- Real-time chat interface
- AI-powered answers about Fortnite
- Chat history persistence
- Serverless and scalable backend
- Minimal to zero cost for typical usage

## Tech Stack

- **Backend:** Python, Flask
- **AI Model:** Google Gemini 1.5 Pro
- **Database:** Google Cloud Firestore (NoSQL)
- **Hosting:** Google Cloud Run (Serverless Containers)
- **Containerization:** Docker
- **Build & Registry:** Google Cloud Build, Google Artifact Registry

## Local Setup

1.  **Clone the repository:**
    ```bash
    git clone <YOUR_REPOSITORY_URL>
    cd fortnite-chat-app
    ```

2.  **Create a virtual environment and install dependencies:**
    ```bash
    python3 -m venv venv
    source venv/bin/activate
    pip install -r requirements.txt
    ```

3.  **Set up environment variables:**
    Create a `.env` file in the root directory and add your Gemini API key:
    ```
    GEMINI_API_KEY=your_api_key_here
    ```

4.  **Run the application:**
    ```bash
    flask run
    ```

## Deployment to Google Cloud

The application is deployed as a container to Cloud Run. The process involves:
1.  Enabling the required Google Cloud APIs (Cloud Run, Firestore, Artifact Registry, Cloud Build).
2.  Building the container image using Cloud Build and pushing it to Artifact Registry.
3.  Deploying the image from Artifact Registry to Cloud Run, passing the `GEMINI_API_KEY` as a secret or environment variable.