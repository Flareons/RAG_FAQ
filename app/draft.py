# from dotenv import load_dotenv
# import os
# from rag.llm.chat_model import generate_chat_model
# from langchain_community.vectorstores import FAISS
# from rag.llm.embedding_model import generate_embedding_model
# from langchain.agents import create_agent
# from langchain.messages import HumanMessage

# load_dotenv()

# GEMINI_API_KEY = os.getenv("GEMINI_API_KEY")

# chat_model = generate_chat_model(GEMINI_API_KEY)

# embedding_model = generate_embedding_model(GEMINI_API_KEY)

# vector_store = FAISS.load_local("faiss_db", embedding_model, allow_dangerous_deserialization=True)

# system_prompt = f"""
# Bạn có nhiệm vụ cải thiện câu hỏi của người dùng để truy xuất thông tin chính xác hơn cho hệ thống RAG
# Bạn chỉ cần trả về câu hỏi đã được cải thiện.
# """

# agent = create_agent(
#     model=chat_model,
#     system_prompt=system_prompt
# )

# question = "Giá của sản phẩm Nova  là bao nhiêu?"

# response = agent.invoke({
#     'messages': [
#         HumanMessage(content=(
#             question
#         ))
#     ]
# })

# print("Câu hỏi đã được cải thiện và phản hồi:", response['messages'][-1].content)
