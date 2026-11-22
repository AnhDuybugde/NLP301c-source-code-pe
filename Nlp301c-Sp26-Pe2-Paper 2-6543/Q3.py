"""
Question 3: (3 marks)
Write a program to extract all valid job titles from a recruitment post.
A valid job title:
- Starts with an uppercase letter
- Contains only letters and spaces
- Must be at least 2 words long

Input: A string containing a job posting.
Desired Output: A list of job titles in order of appearance.

Example:
Input: "We are hiring Data Scientist and Software Engineer. Join our team as a Junior Developer!"
Output: ['Data Scientist', 'Software Engineer', 'Junior Developer']
"""

import re


def extract_job_titles(job_posting):
    # Regular expression to match valid job titles
    pattern = r'\b[A-Z][a-zA-Z]*(?:\s+[A-Z][a-zA-Z]*)+\b'
    return re.findall(pattern, job_posting)

if __name__ == "__main__":
    job_posting = "We are hiring Data Scientist and Software Engineer. Join our team as a Junior Developer!"
    result = extract_job_titles(job_posting)
    print("Input:", job_posting)
    print("Output:", result)