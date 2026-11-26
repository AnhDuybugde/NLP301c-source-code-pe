""""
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

def count_word_frequency(review_text):
    dictionary = dict()
    tokens = re.findall(r'\b\w+\b', review_text.lower())
    for token in tokens:
        dictionary[token] = dictionary.get(token, 0) + 1
    return dict(sorted(dictionary.items()))

if __name__ == "__main__":
    input_review = "This phone is great! This phone is fast, and this phone is reliable."
    output_frequency = count_word_frequency(input_review)
    print("Input:", input_review)
    print("Output:", output_frequency)