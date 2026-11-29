"""
Question 3: (3 marks)

Write a program to extract all valid job titles from a recruitment post.

A valid job title:
- Starts with an uppercase letter
- Contains only letters and spaces
- Must be at least 2 words long

Input: A string containing a job posting.
Desired Output: A list of job titles in order of appearance.

Example:
Input: "We are hiring Data Scientist and Software Engineer. Join our team as a Junior Developer!"
Output: ['Data Scientist', 'Software Engineer', 'Junior Developer']
"""

import re

def jobt_tittles(text):
    # Bắt cụm gồm ít nhất 2 từ viết hoa chữ cái đầu liên tiếp (chỉ chứa chữ cái và khoảng trắng)
    pattern = r'\b[A-Z][a-zA-Z]*(?:\s+[A-Z][a-zA-Z]*)+\b'
    tokens = re.findall(pattern, text)
    return tokens

if __name__ == "__main__":
    text = "We are hiring Data Scientist and Software Engineer. Join our team as a Junior Developer!"
    result = jobt_tittles(text)
    print(result)    