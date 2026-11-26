"""
Question 3: (3 marks)

Write a program to split a paragraph into sentences using period, question mark, or exclamation mark. Return all sentences containing a query word as a complete word, case-insensitively.

Requirements: Implement the solution as a function and demonstrate it using the sample input.

Input: A paragraph and a query.

Desired Output: A list.

Example:

Input: 
Paragraph: "Python is popular. NLP uses Python! Is Java useful?"
Query: "python"

Output: ['Python is popular.', 'NLP uses Python!']
"""

def search_sentences_by_query(paragraph, query):
    # TODO: Implement your solution here
    pass

if __name__ == "__main__":
    sample_paragraph = "Python is popular. NLP uses Python! Is Java useful?"
    sample_query = "python"
    result = search_sentences_by_query(sample_paragraph, sample_query)
    print(f"Paragraph: {sample_paragraph}")
    print(f"Query: {sample_query}")
    print(f"Output: {result}")
