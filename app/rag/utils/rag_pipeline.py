from langchain.messages import HumanMessage
from langchain.agents import create_agent


def generate_response(chat_model, messages, vector_store):
    #Cải thiện câu hỏi của người dùng
    # prompt_mess_enhance = f"""
    # Bạn có nhiệm vụ cải thiện câu hỏi của người dùng để truy xuất thông tin chính xác hơn cho hệ thống RAG
    # Bạn chỉ cần trả về câu hỏi đã được cải thiện.
    # """

    # agent = create_agent(
    #     model=chat_model,
    #     system_prompt=prompt_mess_enhance
    # )

    # response = agent.invoke({
    #     'messages': [
    #         HumanMessage(content=(
    #             messages
    #         ))
    #     ]
    # })

    # enhanced_message = response['messages'][-1].content

    # print("Câu hỏi đã được cải thiện:", enhanced_message)

    #Truy vấn dữ liệu từ FAISS với câu hỏi đã cải thiện
    print(type(vector_store))
    highest_score_docs = vector_store.similarity_search_with_score(messages, k=10)
    vis = "\n".join([f"Điểm tương đồng: {doc[1]},\n Nội dung:\n {doc[0].page_content}\n---------------------------------------------\n" for doc in highest_score_docs])
    print("Tài liệu truy xuất được (với điểm tương đồng):\n", vis)
    #Tạo câu trả lời dựa trên tài liệu đã truy xuất
    context = "\n".join([doc[0].page_content for doc in highest_score_docs])

    final_prompt = f"""
    Bạn là một nhân viên chăm sóc khách hàng.
    Bạn có nhiệm vụ trả lời các câu hỏi của khách hàng dựa trên tài liệu cung cấp bên dưới.
    Néu bạn không tìm thấy câu trả lời trong tài liệu, hãy thẳng thắn nói rằng bạn không biết thay vì tự tạo ra câu trả lời.
    Chỉ sử dụng những cột thông tin liên quan đến câu hỏi để trả lời.

    Ví dụ: 
    Nếu câu hỏi về giá cả, chỉ sử dụng thông tin liên quan đến giá cả để trả lời.
    Nếu câu hỏi về tính năng sản phẩm, chỉ sử dụng thông tin liên quan đến tính năng sản phẩm để trả lời.
    Nếu là câu hỏi về giới thiện đề xuất sản phẩm, hãy giới thiệu toàn bộ sản phẩm liên quan đến câu hỏi được lấy ra từ tài liệu.
    Không sử dụng các thông tin không liên quan như STT hay ID tài liệu.

    Thông tin trả lời cần rõ ràng, chính xác và đầy đủ.
    Sử dụng tiếng việt với ngôn ngữ tự nhiên, thân thiện và dễ hiểu.
    
    Tài liệu:{context}

    Câu hỏi: {messages}
    """

    final_response = chat_model.invoke(final_prompt)

    return final_response
    



