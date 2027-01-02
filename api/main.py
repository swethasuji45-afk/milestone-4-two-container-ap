
from fastapi import FastAPI

app = FastAPI()

@app.get("/")
def home():
    return {
        "message": "API Container is running"
    }

@app.get("/api/message")
def get_message():
    return {
        "message": "Hello! Web and API containers connected successfully!"
    }
  
