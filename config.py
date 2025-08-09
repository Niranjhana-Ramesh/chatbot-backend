import os

# These will raise a KeyError at startup if not set in your environment
COHERE_API_KEY    = os.environ["COHERE_API_KEY"]
SUMMARIZE_API_KEY = os.environ["SUMMARIZE_API_KEY"]
OPENAI_API_KEY    = os.environ["OPENAI_API_KEY"]
GROQ_API_KEY      = os.environ["GROQ_API_KEY"]
