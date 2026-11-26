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

def jaccard_similarity(sentence1, sentence2):
    

if __name__ == "__main__":
    s1 = "I love natural language processing"
    s2 = "I love language models"
    result = jaccard_similarity(s1, s2)
    print(f"Sentence 1: {s1}")
    print(f"Sentence 2: {s2}")
    print(f"Output: {result}")
