"""
Question 4: (3 marks)

Write a program that extracts keywords from a sentence by removing common stopwords.
Requirements:
1. Convert the text to lowercase.
2. Remove punctuation marks (.,!?).
3. Split the sentence into words.
4. Remove the following stopwords:
    ['the', 'is', 'and', 'in', 'on', 'at', 'to', 'a', 'an']
5. Return the remaining words in the order they appear.

Input: A string containing the sentence.
Desired Output: A list of keywords.

Example:
Input: "AI is transforming the world and creating opportunities in technology"
Output: ['ai', 'transforming', 'world', 'creating', 'opportunities', 'technology']
Input: "The students are working on a project in natural language processing"
Output: ['students', 'are', 'working', 'project', 'natural', 'language', 'processing']
"""

import re

def extract_keywwords(text):
    stopwords = ['the', 'is', 'and', 'in', 'on', 'at', 'to', 'a', 'an']
    text = re.sub(r'[.,!?]', '', text.lower())
    
    tokens = re.findall(r'\b\w+\b', text)
    remain_tokens = [w for w in tokens if w not in stopwords]
    return remain_tokens

if __name__ == "__main__":
    text1 = "AI is transforming the world and creating opportunities in technology"
    result1 = extract_keywwords(text1)
    print(result1)   

    text2 = "The students are working on a project in natural language processing"
    result2 = extract_keywwords(text2)
    print(result2)   