"""
Question 4: (3 marks)

Write a program that analyzes a chatbot conversation and determines whether the conversation contains repeated questions.

Rules:
• A repeated question is the same sentence ending with "?" appearing more than once
• Ignore case differences

Input: A string containing conversation text.

Desired Output:
Return True if there is a repeated question, otherwise False.

Example:
Input: "Where is the library? What time does it open? Where is the library?"
Output: True

Input: "How are you? What is your name?"
Output: False
"""

import re
from collections import Counter

def repeat_question(text):
    # Tách câu bằng re.split theo dấu '?' và bỏ chuỗi rỗng
    question_sentences = [s.strip() for s in re.split(r'\?', text.lower()) if s.strip()]

    # Kiểm tra xem có câu hỏi nào xuất hiện nhiều hơn 1 lần không
    counts = Counter(question_sentences)
    return any(value > 1 for value in counts.values())

if __name__ == "__main__":
    text1 = "Where is the library? What time does it open? Where is the library?"
    result1 = repeat_question(text1)
    print(result1) 

    text2 = "How are you? What is your name?"
    result2 = repeat_question(text2)
    print(result2)     