"""
Question 1: (2 marks)

Write a program to count how many words in a customer feedback contain all lowercase letters only.

Input: A string containing the text. A string containing feedback text.
Desired Output: An integer representing the number of words written entirely in lowercase.

Example:
Input: "This product is amazing and works Perfectly."
Output: 5
"""

import re

def extract_lower(text):
    lower_case = re.findall(r'\b[a-z]+\b', text)
    return len(lower_case)

if __name__ == "__main__":
    text = "This product is amazing and works Perfectly."
    result = extract_lower(text)
    print(result)     