from langchain_openai import OpenAI
from dotenv import load_dotenv

load_dotenv()  # Load environment variables from .env file

llm = OpenAI(model="gpt-3.5-turbo-instruct")  # Initialize the LLM with the specified model

result = llm.invoke("What is the capital of India?")  # Invoke the LLM with a prompt and print the response
print(result)  # Print the response from the LLM which is a string same as the input prompt.