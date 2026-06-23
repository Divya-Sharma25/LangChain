from langchain_openai import ChatOpenAI
from dotenv import load_dotenv

load_dotenv()  # Load environment variables from .env file
model = ChatOpenAI(model="gpt-4", temperature=0.9)  # Initialize the ChatOpenAI model with the specified model and temperature

result = model.invoke("What is the capital of India?")

print(result) #Ye to meta data ke sath aayega

print(result.content) #agar sirf string chahiye to result.content print karna padega.