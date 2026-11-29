"""
Question 1: (2 marks)

Write a program that analyzes a product review text and counts the frequency of each word.
Requirements:
- Ignore case differences.
- Remove punctuation marks (.,!?)
- Return the result as a dictionary sorted by word alphabetically.

Input: A string containing a product review.
Desired Output:
A dictionary where:
- keys = lowercase words
- values = number of occurrences

Example:
Input:
"This phone is great! This phone is fast, and this phone is reliable."
Output:
{'and':1, 'fast':1, 'great':1, 'is':3, 'phone':3, 'reliable':1, 'this':3}
"""
import re

def extract_frequency(text):
    text = re.sub(r'[.,!?]', '', text.lower())
    tokens = re.findall(r'\b\w+\b', text)

    di = dict()
    for token in tokens:
        di[token] = di.get(token, 0) + 1

    return dict(sorted(di.items()))

if __name__ == "__main__":
    text = "This phone is great! This phone is fast, and this phone is reliable."
    result = extract_frequency(text)
    print(result)     