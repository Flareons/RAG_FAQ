from langchain_google_genai import ChatGoogleGenerativeAI

# Tạo mô hình chat
def generate_chat_model(api_key):

    chat_model = ChatGoogleGenerativeAI(
        model = "gemini-2.0-flash",
        google_api_key = api_key,
        temperature = 0.0,
        max_tokens = 1024,
        timeout = None,
        max_retries = 10,
    )

    return chat_model

