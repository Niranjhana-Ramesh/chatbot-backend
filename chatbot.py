from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from fastapi.responses import StreamingResponse
from langchain_groq import ChatGroq
from pydantic import BaseModel
import config
import uvicorn

app = FastAPI()

# Enable CORS
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],    # In production, restrict this to your domains
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

class QueryRequest(BaseModel):
    query: str

@app.get("/")               # Health-check endpoint
async def health_check():
    return {"status": "ok"}

@app.post("/query")
async def query(request: QueryRequest):
    """Stream chatbot responses token-by-token."""
    try:
        llm = ChatGroq(
            model="llama-3.1-8b-instant",
            temperature=0.7,
            groq_api_key=config.GROQ_API_KEY
        )

        prompt = (
            "You are a super friendly and cheerful chatbot. "
            "Respond warmly and helpfully to the user's query.\n\n"
            f"User: {request.query}"
        )

        def generate():
            for chunk in llm.stream(prompt):
                if chunk.content:
                    yield chunk.content

        return StreamingResponse(generate(), media_type="text/plain")

    except Exception as e:
        return StreamingResponse(
            iter([f"Oops! Something went wrong 😅 Error: {e}"]),
            media_type="text/plain"
        )

if __name__ == "__main__":
    # Local dev only; Render uses the Procfile
    uvicorn.run(app, host="0.0.0.0", port=8000)
