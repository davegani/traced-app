 
from dotenv import load_dotenv

# Load API keys and settings from .env
load_dotenv()

from langchain_openai import ChatOpenAI

# Connect to the OpenAI model
llm = ChatOpenAI(model="gpt-4o-mini")

# Three different prompts
prompts = [
    "Explain solar energy in five simple sentences.",

    "What are the five benefits of installing solar panels "
    "in a residential home in Chennai?",

    "Act as a solar business analyst. Prepare a detailed "
    "business plan for a small solar installation company "
    "in Chennai. Include target customers, marketing strategy, "
    "estimated expenses, revenue opportunities and growth plans."
]

# Send each prompt to OpenAI and print the answer
for i, prompt in enumerate(prompts, start=1):
    print(f"\n========== RUN {i} ==========")
    print("PROMPT:", prompt)

    response = llm.invoke(prompt)

    print("ANSWER:", response.content)

