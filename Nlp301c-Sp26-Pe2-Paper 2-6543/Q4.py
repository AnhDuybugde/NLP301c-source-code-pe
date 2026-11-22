"""
Question 4: (3 marks)
Write a program to process social media captions and return the longest word in each sentence.
Rules:
- Sentences are separated by ., !, ?
- Ignore punctuation
- If multiple longest words exist -> return the first one

Input: A paragraph string.
Desired Output: A list of longest words (one per sentence).

Example:
Input: "AI is transforming industries. NLP is very powerful!"
Output: ['transforming', 'powerful']
"""

import re

def longest_words(paragraph):
    # Split the paragraph into sentences using regex
    sentences = re.split(r'[.!?]', paragraph)
    longest_words_list = []
    
    for sentence in sentences:
        # Remove punctuation and split into words
        words = re.findall(r'\b\w+\b', sentence)
        if words:
            # Find the longest word in the current sentence
            longest_word = max(words, key=len)
            longest_words_list.append(longest_word)
    
    return longest_words_list

if __name__ == "__main__":
    paragraph = "AI is transforming industries. NLP is very powerful!"
    result = longest_words(paragraph)
    print("Input:", paragraph)
    print("Output:", result)