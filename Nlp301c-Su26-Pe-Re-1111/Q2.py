"""
Question 2: (2 marks)

Write a program to compute the term frequency of every word as count divided by total word count. 
Ignore case and punctuation and display words alphabetically with two decimal places.
Requirements: Implement the solution as a function and demonstrate it using the sample input.

Input: A string containing text.
Desired Output: A list.

Example:
Input: "Apple banana apple orange apple"
Output:
apple: 0.60
banana: 0.20
orange: 0.20
"""

import re

def compute_term_frequency(text):
    tokens = re.findall(r'\b\w+\b', text.lower())
    if not tokens:
        return []
        
    total_words = len(tokens)
    result = []
    for word in sorted(set(tokens)):
        tf = tokens.count(word) / total_words
        result.append(f"{word}: {tf:.2f}")
    return result

if __name__ == "__main__":
    sample_input = "Apple banana apple orange apple"
    result = compute_term_frequency(sample_input)
    print("Input:", sample_input)
    print("Output:")
    if isinstance(result, dict):
        for word, tf in result.items():
            print(f"{word}: {tf:.2f}")
    elif isinstance(result, list):
        for item in result:
            print(item)
    else:
        print(result)
