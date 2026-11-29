"""
Question 1: (2 marks)

Write a program to process a system log message by removing all timestamps (digits) and returning a clean message.

Requirements:
- Remove all digits from the text.
- Normalize spaces (no extra spaces between words).

Input: A string representing a system log.
Desired Output: A cleaned string without digits.

Example:
Input: "Error404 occurred at 10:45 on server123"
Output: "Error occurred at : on server"
"""

import re

def process_log(text):
    # 1. Xóa toàn bộ chữ số
    text = re.sub(r'\d+', '', text)

    # 2. Chuẩn hóa khoảng trắng (gộp nhiều khoảng trắng thành 1 và bỏ ở 2 đầu)
    text = re.sub(r'\s+', ' ', text).strip()

    return text

if __name__ == "__main__":
    text = "Error404 occurred at 10:45 on server123"
    result = process_log(text)
    print(f"Output: {result}")