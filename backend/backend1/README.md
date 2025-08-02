# Gemini AI Financial Assistant Backend

## Setup

1. Create a `.env` file with your Gemini API key:

```
GEMINI_API_KEY=your-key-here
```

2. Install dependencies:

```bash
pip install -r requirements.txt
```

3. Run the backend:

```bash
uvicorn main:app --reload --host 0.0.0.0 --port 3000
```

4. Test the endpoint:

POST to `/api/ask` with JSON:
```json
{
  "question": "Suggest some mutual funds",
  "profile": {
    "age": "32",
    "income": "90000",
    "risk": "moderate"
  }
}
```