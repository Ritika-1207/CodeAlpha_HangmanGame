import re
# Open input file
file = open("emails.txt", "r")
text = file.read()
file.close()
# Extract email addresses
emails = re.findall(r'\S+@\S+\.\S+', text)
# Save emails in output file
file = open("extracted_emails.txt", "w")
for email in emails:
    file.write(email + "\n")
file.close()
print("Emails extracted successfully!")
print(emails)
