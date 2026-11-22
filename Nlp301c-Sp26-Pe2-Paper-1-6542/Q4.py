"""
Question 4: (3 marks)
Write a program that checks whether two chatbot responses are semantically identical in terms of word usage.
Rules:
- Ignore case (upper / lower)
- Ignore punctuation (.!?)
- Ignore word order
- Compare based on word frequency

Input: Two strings (two sentences).
Desired Output: True or False

Example:
Input:
    Sentence 1: "AI will change the world"
    Sentence 2: "the world will change AI"
Output: True

Input:
    Sentence 1: "AI is powerful"
    Sentence 2: "AI is very powerful"
Output: False
"""

def are_responses_semantically_identical(sentence1, sentence2):
    import re
    from collections import Counter

    # Function to clean and tokenize the sentences
    def clean_and_tokenize(sentence):
        # Remove punctuation and convert to lowercase
        cleaned_sentence = re.sub(r'[^\w\s]', '', sentence.lower())
        # Tokenize the sentence into words
        tokens = cleaned_sentence.split()
        return tokens

    # Clean and tokenize both sentences
    tokens1 = clean_and_tokenize(sentence1)
    tokens2 = clean_and_tokenize(sentence2)

    # Count word frequencies for both sentences
    freq1 = Counter(tokens1)
    freq2 = Counter(tokens2)

    # Compare the frequency dictionaries
    return freq1 == freq2