import re

# Sample text
text = "Emails: user1@domain.com, user2@exclude.com, user3@domain.com"

# Regex pattern: match all emails except those ending with exclude.com
emails = re.findall(
    r"\b[A-Za-z0-9._%+-]+@(?!exclude\.com\b)[A-Za-z0-9.-]+\.[A-Za-z]{2,}\b",
    text
)

print("Filtered emails:", emails)

