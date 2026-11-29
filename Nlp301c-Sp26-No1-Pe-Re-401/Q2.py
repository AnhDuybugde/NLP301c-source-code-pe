"""
Question 2: (2 marks)

Write a program to compute the number of unique bigrams (two-word sequences) in a product description.

Input: A string containing a product description.
Desired Output: An integer representing the number of unique bigrams.

Example:
Input: "smart phone with smart features and smart design"
Output: 7

Explanation (bigrams):
- smart phone
- phone with
- with smart
- smart features
- features and
- and smart
- smart design

→ unique = 7
"""

import re

def unique_bigrams(text):
    tokens = re.findall(r'\b\w+\b', text)
    lens = len(tokens)
    se = set()
    for i in range(1, lens):
        se.add((tokens[i-1], tokens[i]))
    return len(se)

if __name__ == "__main__":
    text = "smart phone with smart features and smart design"
    result = unique_bigrams(text)
    print(f"Output: {result}")