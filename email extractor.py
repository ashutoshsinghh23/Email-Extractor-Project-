import re

# Read text file
with open("data.txt", "r") as file:
    content = file.read()

# Extract emails
emails = re.findall(
    r"[a-zA-Z0-9._%+-]+@[a-zA-Z0-9.-]+\.[a-zA-Z]{2,}",
    content
)

# Save emails
with open("emails.txt", "w") as file:
    for email in emails:
        file.write(email + "\n")

print("Emails extracted successfully!")