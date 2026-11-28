"""
Question 3: (3 marks)

Write a program that extracts all capitalized words from a news headline.
Rules:
- A capitalized word starts with an uppercase letter
- The rest of the characters must be letters only
- Return them in order of appearance

Input: A string containing a news headline.
Desired Output: A list of capitalized words.

Example:
Input: "Apple announces new AI System in California"
Output: ['Apple', 'System', 'California']
"""

import re

def extract_capitalized_words(text):
    pattern = r'\b[A-Z][a-z]+\b'
    capi = re.findall(pattern, text)
    return capi

if __name__ == "__main__":
    text = "Apple announces new AI System in California"
    result = extract_capitalized_words(text)
    print(f"Output: {result}")