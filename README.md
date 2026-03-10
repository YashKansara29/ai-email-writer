# ✉️ AI Email Architect

A full-stack, AI-powered web application that generates professional, context-aware emails.

This project serves as a foundational implementation of **LLM orchestration**, demonstrating how to bridge modern frontend interfaces with powerful generative models using a high-performance backend. It is designed as a stepping stone toward building more complex, stateful AI systems and multi-turn conversational architectures.

## 🚀 Tech Stack

- **Backend:** FastAPI (Python) - Chosen for its high performance, asynchronous capabilities, and automatic OpenAPI documentation.
- **AI Model:** Google Gemini 2.5 Flash via the modern `google-genai` SDK.
- **Frontend:** Vanilla JavaScript and HTML5.
- **Styling:** Tailwind CSS (via CDN) for a modern, responsive, and glassmorphism-inspired UI.

## ✨ Core Features

- **Prompt Engineering:** Dynamically injects user context (topic) and constraints (tone) into system instructions for the LLM.
- **RESTful Architecture:** Clean separation of concerns between the client interface and the AI processing server.
- **Modern UI/UX:** Features loading states, error handling, and a one-click "Copy to Clipboard" utility.
- **CORS Configuration:** Fully configured middleware to allow cross-origin requests between the frontend and backend.

## 🛠️ Installation & Setup

### 1. Clone the repository

````bash
git clone [https://github.com/yourusername/ai-email-writer.git](https://github.com/yourusername/ai-email-writer.git)
cd ai-email-writer


### 2. Set up a Virtual Environment

```bash
python -m venv venv
# Windows:
.\venv\Scripts\activate
# Mac/Linux:
source venv/bin/activate

````

### 3. Install Dependencies

```bash
pip install -r requirements.txt

```

### 4. Configure Environment Variables

Create a `.env` file in the root directory and add your Google Gemini API key:

```env
GEMINI_API_KEY=your_actual_api_key_here

```

### 5. Run the Application

Start the FastAPI backend:

```bash
uvicorn app.main:app --reload

```

Then, open `frontend/index.html` in any modern web browser.

---

## 🧠 Development Journey: Problems & Solutions

Building this project involved navigating several environment and integration challenges. Documenting these ensures reproducible builds and better debugging in the future:

### Issue 1: `uvicorn: command not found`

- **The Problem:** The terminal could not recognize `uvicorn` as an executable, despite it being installed, due to Windows PATH configuration issues.
- **The Solution:** Implemented Python Virtual Environments (`venv`) to isolate dependencies and explicitly map executable paths. Alternatively, executing the module directly via `python -m uvicorn app.main:app --reload` bypassed the system path issue entirely.

### Issue 2: `405 Method Not Allowed` on API Endpoint

- **The Problem:** Attempting to test the `/generate-email` endpoint by navigating to it in a web browser resulted in a 405 error.
- **The Solution:** Browsers execute `GET` requests by default, but the endpoint was designed to receive data via a `POST` request. Transitioned to testing via FastAPI's built-in Swagger UI (`http://127.0.0.1:8000/docs`) and `curl` commands to properly send JSON payloads.

### Issue 3: `500 Internal Server Error (404 Model Not Found)`

- **The Problem:** The backend crashed when calling the Gemini API, returning an error that `gemini-1.5-flash` was not found.
- **The Solution:** Identified that the model version was deprecated and the `google-generativeai` SDK was classified as legacy. Refactored the backend to use the modern, production-ready `google-genai` SDK and upgraded the model pipeline to `gemini-2.5-flash` for improved stability and performance.

## 🔮 Future Scope

- **Memory Integration:** Transitioning from stateless, single-prompt generation to a stateful chat API to allow users to refine the generated emails (e.g., "Make the second paragraph shorter").
- **Auth & Rate Limiting:** Adding user authentication and API rate limiting to protect the LLM endpoints.
