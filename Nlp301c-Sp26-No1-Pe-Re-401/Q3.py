"""
Question 3: (3 marks)

Write a program to extract all forum tags from a post.

A tag:
- Starts with $
- Followed by letters only (no digits, no punctuation).

Input: A string containing a forum post.
Desired Output: A list of valid tags in the order they appear.

Example:
Input: "Discussing $AI and $MachineLearning in $2025 trends and $DataScience!"
Output: ['$AI', '$MachineLearning', '$DataScience']
"""

import re

def extract_forum_tags(text):
    pattern = r'(?<!\S)\$[a-zA-Z]+(?![a-zA-Z0-9_])'
    tags = re.findall(pattern, text)
    return tags

if __name__ == "__main__":
    text = "Discussing $AI and $MachineLearning in $2025 trends and $DataScience!"
    result = extract_forum_tags(text)
    print(f"Output: {result}")