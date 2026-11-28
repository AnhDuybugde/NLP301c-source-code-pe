""""
Question 1: (2 marks)

Write a program that extracts all email addresses from a given text.
Rules:
- An email address must contain @
- It must contain at least one . after @
- Return the email addresses in the order they appear

Input: A string containing text.
Desired Output: A list of email addresses.

Example:
Input: "Please contact us at support@fpt.com or admin@khoahoc.org for assistance."
Output: ['support@fpt.com', 'admin@khoahoc.org']
"""
import re

import re

def extract_emails(text):
    pattern = r'[\w.+-]+@[\w-]+\.[\w.-]+'
    email = re.findall(pattern, text)
    return email

if __name__ == "__main__":
    text = "Please contact us at support@fpt.com or admin@khoahoc.org for assistance."
    result = extract_emails(text)
    print(f"Output: {result}")