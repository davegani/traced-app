 
import os
from dotenv import load_dotenv
from langsmith import traceable

load_dotenv(override=True)

os.environ["LANGSMITH_TRACING"] = "true"

@traceable(name="My First LangSmith Trace")
def my_test_function():
    print("Running my first LangSmith trace!")
    return "LangSmith tracing is successful!"

result = my_test_function()

print("Result:", result)
print("Check LangSmith Projects for your trace.")
