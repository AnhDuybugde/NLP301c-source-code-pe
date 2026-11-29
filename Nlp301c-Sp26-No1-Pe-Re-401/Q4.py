"""
Question 4: (3 marks)

Write a program that checks whether two chatbot responses are semantically identical in terms of word usage.

Rules:
- Ignore case.
- Ignore punctuation.
- Ignore word order.
- Compare based on word frequency.

Input: Two strings (two sentences).
Desired Output: True or False.

Example 1:
Input:
Sentence 1: "AI will change the world"
Sentence 2: "the world will change AI"
Output: True

Example 2:
Input:
Sentence 1: "AI is powerful"
Sentence 2: "AI is very powerful"
Output: Falses
"""

import re
from collections import Counter

def are_responses_identical(text1, text2):
    def get_word_freq(text):
        # Bỏ qua hoa/thường và dấu câu, tách từ
        tokens = re.findall(r'\b\w+\b', text.lower())
        return Counter(tokens)

    return get_word_freq(text1) == get_word_freq(text2)

if __name__ == "__main__":
    s1_a = "AI will change the world"
    s1_b = "the world will change AI"
    print(f"Example 1: {are_responses_identical(s1_a, s1_b)}")  # Output: True

    s2_a = "AI is powerful"
    s2_b = "AI is very powerful"
    print(f"Example 2: {are_responses_identical(s2_a, s2_b)}")  # Output: False