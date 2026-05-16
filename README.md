# Smart Board WebDev

An AI-powered Smart Drawing Board (Calculator) that lets you draw mathematical expressions on a canvas and uses Google Gemini AI to solve them.

## Prerequisites

- Node.js (v18+)
- Python (3.13+)
- Gemini API Key

## Setup & Running

This project contains two main parts: a React frontend and a FastAPI backend. Both need to be running simultaneously.

### 1. Backend Setup

1. Navigate to the backend directory:
   ```bash
   cd cal-be-main/cal-be-main
   ```
2. Install the required Python dependencies:
   ```bash
   pip install -r requirements.txt
   ```
3. Create a `.env` file inside `cal-be-main/cal-be-main` and add your Gemini API Key:
   ```env
   GEMINI_API_KEY="your_api_key_here"
   ```
4. Start the FastAPI server:
   ```bash
   python main.py
   ```
   The backend will run on `http://localhost:8900`.

### 2. Frontend Setup

1. Navigate to the frontend directory:
   ```bash
   cd cal-fe-main/cal-fe-main
   ```
2. Install the Node modules:
   ```bash
   npm install
   ```
3. Create a `.env` file inside `cal-fe-main/cal-fe-main` with the backend URL:
   ```env
   VITE_API_URL="http://localhost:8900"
   ```
4. Start the frontend development server:
   ```bash
   npm run dev
   ```
   The frontend will run on `http://localhost:5173`.

## Usage

1. Open `http://localhost:5173` in your browser.
2. Draw a mathematical expression on the canvas (e.g., `2+2`).
3. Click the **Run** button to get the solution from Gemini AI.
