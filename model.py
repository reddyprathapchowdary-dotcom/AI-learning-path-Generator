from langchain_groq import ChatGroq
from langfuse.langchain import CallbackHandler
from dotenv import load_dotenv
import os

# Load environment variables
load_dotenv()

# Langfuse callback
langfuse_handler = CallbackHandler()

# LLM
llm = ChatGroq(
    groq_api_key=os.getenv("GROQ_API_KEY"),
    model_name="llama-3.1-8b-instant",
    temperature=0.7,
    callbacks=[langfuse_handler]
)
