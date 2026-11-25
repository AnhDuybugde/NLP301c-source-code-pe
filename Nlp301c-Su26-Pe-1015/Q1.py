"""
Question 1: (2 marks)
Write a Python program that removes leading and trailing spaces, 
replaces multiple spaces with a single space, 
and converts the text to sentence case
Requirements: Implement the solution as a function and demonstrate it using the sample input.

Input: A string
Desired Output: A string

Example:
Input: "   nATURAL     LANGUAGE    PROCESSING is FUN."
Output: "Natural language processing is fun."
"""

import re
def format_sentence(text):
    removed_space = text.strip()  # Remove leading and trailing spaces
    single_space = re.sub(r'\s+', ' ', removed_space)  # Replace multiple spaces with a single space
    sentence_case = single_space.capitalize()  # Convert to sentence case
    return sentence_case

if __name__ == "__main__":
    sample_input = "   nATURAL     LANGUAGE    PROCESSING is FUN."
    result = format_sentence(sample_input)
    print("Input:", sample_input)
    print("Output:", result)
