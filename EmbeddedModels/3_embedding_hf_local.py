from langchain_huggingface import HuggingFaceEmbeddings

embedding = HuggingFaceEmbeddings(model="sentence-transformers/all-MiniLM-L6-v2")

documents = [
  "Delhi is the capital of India",
  "Mumbai is the financial capital of India",
  "Bangalore is the IT capital of India"
]

vector = embedding.embed_documents(documents)
print(str(vector))