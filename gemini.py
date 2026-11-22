import os
import google.generativeai as genai

# Lấy API Key từ biến môi trường GEMINI_API_KEY
api_key = os.getenv("GEMINI_API_KEY")
if not api_key:
    raise ValueError("Vui lòng thiết lập biến môi trường GEMINI_API_KEY trước khi chạy script.")

genai.configure(api_key=api_key)

# Chọn model Gemini Flash
model = genai.GenerativeModel('gemini-1.5-flash') # Hoặc 'gemini-2.0-flash'

# Nội dung yêu cầu
content = """
Write a python program that takes a sentence as input 
and outputs the longest word in the sentence
"""

# Tạo completion
response = model.generate_content(
    content,
    generation_config=genai.types.GenerationConfig(
        temperature=0.1  # Điều chỉnh độ sáng tạo nếu muốn
    )
)

# In kết quả
print(response.text)
