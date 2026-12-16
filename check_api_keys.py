
import os
from dotenv import load_dotenv

load_dotenv(override=True)

print("OpenAI key loaded:", bool(os.getenv("OPENAI_API_KEY")))
print("LangSmith key loaded:", bool(os.getenv("LANGSMITH_API_KEY")))
print("LangSmith project:", os.getenv("LANGSMITH_PROJECT"))
