"""
Question 4: (3 marks)

Write a program to process social media captions and return the longest word in each sentence.

Rules:
- Sentences are separated by . , ! , ?
- Ignore punctuation
- If multiple longest words exist → return the first one

Input: A paragraph string.
Desired Output: A list of longest words (one per sentence).

Example:
Input: "AI is transforming industries. NLP is very powerful!"
Output: ['transforming', 'powerful']
"""

import re

def longest_word(text):
    sentences = re.split(r'[.!?]+', text)
    li = []
    for sentence in sentences:
        tokens = re.findall(r'\b\w+\b', sentence)
        if not tokens:
            continue
        li.append(max(tokens, key=len))
    return li

if __name__ == "__main__":
    text = "AI is transforming industries. NLP is very powerful!"
    result = longest_word(text)
    print(result)    