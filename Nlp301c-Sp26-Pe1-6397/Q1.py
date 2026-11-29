"""
Question 1: (2 marks)

Write a program that extracts all email addresses from a given text.

Rules:
• An email address must contain @
• It must contain at least one dot after @
• Return the email addresses in the order they appear

Input: A string containing text.
Desired Output: A list of email addresses.

Example:
Input: "Please contact us at support@fpt.com or admin@khoahoc.org for assistance."
Output: ['support@fpt.com', 'admin@khoahoc.org']
"""

import re

def extract_email(text):
    # Cho phép chữ, số, ., _, +, - trước @ và ít nhất một dấu . sau @ (hỗ trợ tên miền nhiều cấp như .edu.vn)
    pattern = r'[a-zA-Z0-9._+-]+@[a-zA-Z0-9-]+(?:\.[a-zA-Z0-9-]+)+'
    email = re.findall(pattern, text)

    return email

if __name__ == "__main__":
    text = "Please contact us at support@fpt.com or admin@khoahoc.org for assistance."
    result = extract_email(text)
    print(result)     