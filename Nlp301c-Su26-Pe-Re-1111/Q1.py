"""
Question 1: (2 marks)

Write a program to calculate the Jaccard similarity between 
two sentences using unique lowercase words and ignoring 
punctuation. Round the result to two decimal places.
Requirements: Implement the solution as a function and demonstrate it using the sample input.

Input: two strings.
Desired Output: real number with two decimal places.

Example:

Input:
Sentence 1: "I love natural language processing"
Sentence 2: "I love language models"
Output: 0.50
"""
import re

def jaccard_similarity(sentence1, sentence2):
    def tokenize(sentence):
        # cleaned
        sentence = re.sub(r'[^\w\s]', '', sentence.lower())

        # split
        token = sentence.split()
        return token 

    unique_token1 = set(tokenize(sentence1))
    unique_token2 = set(tokenize(sentence2))

    intersection = unique_token1 & unique_token2
    union = unique_token1 | unique_token2

    if not union:
        similarity = 0.0
    else:
        similarity = len(intersection) / len(union)

    return round(similarity, 2)

if __name__ == "__main__":
    s1 = "I love natural language processing"
    s2 = "I love language models"
    result = jaccard_similarity(s1, s2)
    print(f"Sentence 1: {s1}")
    print(f"Sentence 2: {s2}")
    print(f"Output: {result}")
