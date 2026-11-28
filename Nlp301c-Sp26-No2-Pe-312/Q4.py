"""
Question 4: (3 marks)

Write a program that analyzes a chatbot conversation and determines whether the conversation contains repeated questions.
Rules:
- A repeated question is the same sentence ending with '?' appearing more than once
- Ignore case differences

Input: A string containing conversation text.
Desired Output: Return True if there is a repeated question, otherwise False

Example 1:
Input: "Where is the library? What time does it open? Where is the library?"
Output: True

Example 2:
Input: "How are you? What is your name?"
Output: False
"""

import re

def repeat_sentence(text):
    # Lấy tất cả các câu kết thúc bằng '?' và chuyển về chữ thường
    questions = [q.strip() for q in re.findall(r'[^.!?]+\?', text.lower())]
    
    seen = set()
    for q in questions:
        if q in seen:
            return True
        seen.add(q)
        
    return False

if __name__ == "__main__":
    s1 = "Where is the library? What time does it open? Where is the library?"
    s2 = "How are you? What is your name?"
    result1 = repeat_sentence(s1)
    result2 = repeat_sentence(s2)
    print(f"Output: {result1}")
    print(f"Output: {result2}")
