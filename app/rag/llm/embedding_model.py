from langchain_google_genai import GoogleGenerativeAIEmbeddings

def generate_embedding_model(api_key):

    embedding_model = GoogleGenerativeAIEmbeddings(
        model="models/text-embedding-004", 
        google_api_key=api_key
    )

    return embedding_model