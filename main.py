import os
from dotenv import load_dotenv
from azure.search.documents import SearchClient
from azure.core.credentials import AzureKeyCredential
from openai import AzureOpenAI

# Load environment variables
load_dotenv()

# Azure OpenAI
AZURE_OPENAI_KEY = os.getenv("AZURE_OPENAI_API_KEY")
AZURE_OPENAI_ENDPOINT = os.getenv("AZURE_OPENAI_ENDPOINT")
AZURE_OPENAI_DEPLOYMENT = os.getenv("AZURE_OPENAI_DEPLOYMENT")
AZURE_OPENAI_VERSION = os.getenv("AZURE_OPENAI_VERSION")

# Azure Cognitive Search
SEARCH_ENDPOINT = os.getenv("AZURE_SEARCH_ENDPOINT")
SEARCH_KEY = os.getenv("AZURE_SEARCH_API_KEY")
SEARCH_INDEX_NAME = os.getenv("AZURE_SEARCH_INDEX_NAME")
STORAGE_URL = os.getenv("AZURE_STORAGE_ACCOUNT_URL")
CONTAINER_NAME = os.getenv("BLOB_CONTAINER_NAME")

#AZURE OPENAI CLIENT
client = AzureOpenAI(
    api_key=AZURE_OPENAI_KEY,
    azure_endpoint=AZURE_OPENAI_ENDPOINT,
    api_version=AZURE_OPENAI_VERSION
)

#AZURE SEARCH CLIENT
search_client = SearchClient(
    endpoint=SEARCH_ENDPOINT,
    index_name=SEARCH_INDEX_NAME,
    credential=AzureKeyCredential(SEARCH_KEY)
)

# Search documents with folder filter
def search_user_documents(query, username="jeenutha", top_k=3):

    folder_prefix = f"{STORAGE_URL}/{CONTAINER_NAME}/{username}/"
    upper_bound = folder_prefix + "~"

    filter_expression = (
        f"metadata_storage_path ge '{folder_prefix}' and "
        f"metadata_storage_path lt '{upper_bound}'"
    )

    results = search_client.search(
        search_text=query,
        top=top_k,
        filter=filter_expression,
        select=["*"]

    )

    documents = []
    for r in results:
        documents.append({
            "content": r.get("content", ""),
            "source": r.get("metadata_storage_path", "")
        })
    return documents

# Ask GPT using context
def ask_question(question, username="jeenutha"):
    docs = search_user_documents(question, username=username)
    if not docs:
        return "Sorry, I could not find the answer in the document."

    context = "\n\n".join([f"Source: {d['source']}\nContent: {d['content']}" for d in docs])

    response = client.chat.completions.create(
        model=AZURE_OPENAI_DEPLOYMENT,
        messages=[
            {"role": "system", "content": "You answer questions from documents."},
            {"role": "user", "content": f"Context:\n{context}\n\nQuestion:\n{question}"}
        ],
        max_completion_tokens=300
    )

    return response.choices[0].message.content

# MAIN
if __name__ == "__main__":
    print("-" * 50)
    print("Welcome to Document Question & Answer Bot")
    print("-" * 50)

    while True:
        user_question = input("Enter your question (or type 'exit' to quit): ")
        if user_question.strip().lower() == "exit":
            print("Exiting the bot. Thank you!")
            break

        print("\nPlease wait until your answer is generated...\n")

        answer = ask_question(user_question, username="jeenutha")
        print("💡 Answer:\n")
        print(answer)

