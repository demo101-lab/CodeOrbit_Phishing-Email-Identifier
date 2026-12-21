
# Phishing Email Identifier

# Take email details from user
sender = input("Enter sender email: ")
subject = input("Enter email subject: ")
message = input("Enter email message: ")

# Trusted sender list (example addresses)
trusted_senders = [
    "support@google.com",
    "help@microsoft.com",
    "support@amazon.com"
]

# Suspicious words list
suspicious_words = [
    "urgent",
    "immediately",
    "verify your account",
    "password",
    "account blocked",
    "click here",
    "limited time",
    "won a prize"
]

# Store email content in lowercase
email_text = (subject + " " + message).lower()

# Empty list to store warnings
warnings = []

# Check unknown sender
if sender.lower() not in trusted_senders:
    warnings.append("Unknown sender")

# Check suspicious words
for word in suspicious_words:
    if word in email_text:
        warnings.append("Suspicious word found: " + word)

# Check suspicious links
if "http://" in email_text:
    warnings.append("Unsecured HTTP link found")

if "bit.ly" in email_text or "tinyurl.com" in email_text:
    warnings.append("Shortened link found")

# Check personal information requests
if "password" in email_text or "bank details" in email_text:
    warnings.append("Sensitive information requested")

# Display result
print("\n------ EMAIL ANALYSIS ------")

if len(warnings) > 0:
    print("Result: Suspicious Email!")

    print("\nWarning Signs:")
    for warning in warnings:
        print("-", warning)

else:
    print("Result: No obvious warning signs found.")

print("\nPlease check links and sender authenticity manually.")
