# Phishing & Malicious Website Detector

A full-stack web application that detects phishing and malicious websites using a hybrid AI model.

## Project structure

- `frontend/`: React user interface
- `backend/`: Flask API service
- `models/`: model training and saved model
- `utils/`: URL feature extraction logic

## Setup

### 1. Install backend dependencies

```bash
cd /home/aman/Desktop/Final-Project
python3 -m venv venv
source venv/bin/activate
pip install -r backend/requirements.txt
```

### 2. Train and save the model

```bash
python models/train_model.py
```

This writes `models/phishing_model.joblib`.

### 3. Start the backend

```bash
cd backend
python app.py
```

The API will listen on `http://localhost:5000`.

### 4. Install frontend dependencies and run

```bash
cd frontend
npm install
npm run dev
```

Open the local Vite URL (`http://localhost:3000`) shown in the terminal.

## Usage

- Enter a website URL in the frontend input.
- Click **Scan URL**.
- See the predicted label and confidence score.

## API

- `POST /predict`
- Request JSON: `{ "url": "https://example.com" }`
- Response JSON includes `prediction`, `confidence`, and class probabilities.
