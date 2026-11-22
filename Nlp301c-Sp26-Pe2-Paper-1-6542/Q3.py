"""
Question 3: (3 marks)
Write a program to extract all forum tags from a post.
A tag:
- starts with $
- followed by letters only (no digits, no punctuation)

Input: A string containing a forum post.
Desired Output: A list of valid tags in the order they appear.

Example:
Input: "Discussing $AI and $MachineLearning in $2025 trends and $DataScience!"
Output: ['$AI', '$MachineLearning', '$DataScience']
"""
import re

def extract_tags(forum_post):
    # Tìm tất cả cụm bắt đầu bằng '$' và theo sau bởi 1 hoặc nhiều chữ cái (a-z, A-Z)
    # (?<!\w) đảm bảo '$' nằm ở đầu từ, và (?![a-zA-Z0-9_]) đảm bảo sau chữ cái không dính liền số/ký tự từ (ví dụ loại bỏ $AI2025)
    return re.findall(r'(?<!\S)\$[a-zA-Z]+(?![a-zA-Z0-9])', forum_post)

if __name__ == "__main__":
    input_message = "Discussing $AI and $MachineLearning in $2025 trends and $DataScience!"
    output_message = extract_tags(input_message)
    print("Input:", input_message)
    print("Output:", output_message)