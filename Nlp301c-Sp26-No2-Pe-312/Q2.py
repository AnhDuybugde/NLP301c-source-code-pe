"""
Question 2: (2 marks)

Write a program that analyzes a movie review and returns all unique positive words.
Positive words list:
    ['good', 'great', 'excellent', 'amazing', 'fantastic']
Requirements:
- Ignore case differences
- Do not include duplicates
- Preserve order of appearance

Input: A string containing a movie review.
Desired Output: A list of positive words found in the review.

Example:
Input: "The movie was amazing and the acting was excellent. Amazing story!"
Output: ['amazing', 'excellent']
"""

import re

def extract_positive_words(text):
    positive_list = ['good', 'great', 'excellent', 'amazing', 'fantastic']
    tokens = re.findall(r'\b\w+\b', text, re.IGNORECASE)

    li = list()
    for token in tokens:
        if token in positive_list and token not in li:
            li.append(token)
    return li

if __name__ == "__main__":
    text = "The movie was amazing and the acting was excellent. Amazing story!"
    result = extract_positive_words(text)
    print(f"Output: {result}")
