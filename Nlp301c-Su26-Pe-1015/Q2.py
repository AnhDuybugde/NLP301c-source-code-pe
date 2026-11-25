"""
Question 2: (2 marks)

Write a program that removes consecutive repeated words while preserving the original order. 
Comparison must be case-insensitive.
Requirements: Implement the solution as a function and demonstrate it using the sample input.

Input: A string
Desired Output: A string

Example:
Input: "This this is is a simple simple simple test"
Output: "This is a simple test"
"""

import re

def remove_consecutive_duplicates(text):
    pattern = r'\b(\w+)(?:\s+\1\b)+'  # Regular expression to match consecutive repeated words
    result = re.sub(pattern, r'\1', text, flags=re.IGNORECASE)
    return result

if __name__ == "__main__":
    sample_input = "This this is is a simple simple simple test"
    result = remove_consecutive_duplicates(sample_input)
    print("Input:", sample_input)
    print("Output:", result)
