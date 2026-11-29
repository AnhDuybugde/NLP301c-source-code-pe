"""
Question 3: (3 marks)

Write a program that determines whether a tweet is spam based on word repetition.
A tweet is considered spam if any word appears more than 3 times.
Requirements:
- Ignore case
- Ignore punctuation
- Words are separated by spaces

Input: A string containing a tweet.
Desired Output:
    True
    if the tweet is spam, otherwise
    False

Example:
Input: "Buy now buy now buy now buy now amazing deal"
Output: True
Input: "I love learning natural language processing"
Output: False
"""

import re

def tweet_spam(text):
    tokens = re.findall(r'\b\w+\b', text.lower())
    di = dict()

    for token in tokens:
        di[token] = di.get(token, 0) + 1

    return any(value > 3 for value in di.values())


if __name__ == "__main__":
    text1 = "Buy now buy now buy now buy now amazing deal"
    result1 = tweet_spam(text1)
    print(result1)   

    text2 = "I love learning natural language processing"
    result2 = tweet_spam(text2)
    print(result2)   