import re
import os

def extract_emails(filename):
    print("📁 Current Directory:", os.getcwd())
    try:
        with open(filename, 'r') as file:
            text = file.read()
            emails = re.findall(r'[a-zA-Z0-9._%+-]+@[a-zA-Z0-9.-]+\.[a-zA-Z]{2,}', text)
            return set(emails)
    except FileNotFoundError:
        print("❌ File not found:", filename)
        return []

def main():
    filename = input("Enter file name: ")
    emails = extract_emails(filename)

    if emails:
        print("✅ Emails Found:")
        for email in emails:
            print(email)
    else:
        print("No emails found.")

if __name__ == "__main__":
    main()
