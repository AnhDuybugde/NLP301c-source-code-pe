"""
Question 1: (2 marks)   
Write a program to process a system log message by removing all timestamps (digits) 
and returning a clean message.   
Requirements:   
- Remove all digits from the text   
- Normalize spaces (no extra spaces between words)   Input: A string representing a system log.
Desired Output: A cleaned string without digits.   Example:
Input: "Error404 occurred at 10:45 on server123"
Output: "Error occurred at : on server"   
"""

def process_log_message(log_message):
    # Remove all digits from the log message
    cleaned_message = ''.join(x for x in log_message if not x.isdigit())
    
    # Normalize spaces (remove extra spaces)
    cleaned_message = ' '.join(cleaned_message.split())
    
    return cleaned_message

if __name__ == "__main__":
    input_message = "Error404 occurred at 10:45 on server123"
    output_message = process_log_message(input_message)
    print("Input:", input_message)
    print("Output:", output_message)