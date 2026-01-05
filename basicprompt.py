from langchain_google_genai import ChatGoogleGenerativeAI
from langchain_core.messages import HumanMessage, SystemMessage

from dotenv import load_dotenv
import os

# Load environment variables
load_dotenv()

print(os.getenv("GEMINI_API_KEY"))


# Initialize Gemini model
llm = ChatGoogleGenerativeAI(
    model="gemini-2.5-flash-lite",
    google_api_key=os.getenv("GEMINI_API_KEY"),
    temperature=0.7
)

# Create a prompt
messages = [
    HumanMessage(content="Explain LangChain to a data engineer in simple terms")
] 

print("Explain LangChain to a data engineer in simple terms")

# Invoke model
response = llm.invoke(messages)

print(response.content)
