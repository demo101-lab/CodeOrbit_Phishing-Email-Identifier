# 🛡️ Phishing Email Identifier

## 📌 About the Project

The **Phishing Email Identifier** is a beginner-friendly Python project designed to identify suspicious emails by checking common phishing indicators.

This project analyzes the sender's email address, subject, and message to detect warning signs such as unknown senders, suspicious keywords, unsafe links, and requests for sensitive information.

The main goal is to spread awareness about email security and help users recognize potential phishing attacks.

## 🎯 Project Objectives

- Identify emails from unknown senders.
- Detect suspicious words and phrases.
- Check for suspicious HTTP and shortened links.
- Identify requests for passwords and banking details.
- Display warning messages for suspicious emails.
- Improve awareness about phishing attacks.

## 🛠️ Technologies Used

- **Language:** Python
- **Concepts:** Strings, Lists, Loops, Conditional Statements
- **Libraries:** No external libraries required.

## ✨ Features

1. **Sender Checking:** Checks whether the sender exists in a predefined trusted sender list.
2. **Keyword Detection:** Detects suspicious words such as urgent, immediately, click here, and verify your account.
3. **Link Detection:** Identifies HTTP links and commonly used URL shorteners.
4. **Sensitive Information Detection:** Checks for requests involving passwords and banking details.
5. **Warning System:** Displays detected warning signs and an analysis result.

## 📂 Project Structure

```text
CodeOrbit_Phishing-Email-Identifier/
│
├── phishing.py
└── README.md
```

## ⚙️ How to Run the Project

### Step 1: Clone the Repository

```bash
git clone https://github.com/demo101-lab/CodeOrbit_Phishing-Email-Identifier.git
```

### Step 2: Open the Project Folder

```bash
cd CodeOrbit_Phishing-Email-Identifier
```

### Step 3: Run the Python File

```bash
python phishing.py
```

## 💻 Sample Input

```text
Enter sender email: random123@gmail.com

Enter email subject: Urgent Account Warning

Enter email message: Your account will be blocked today.
Click here to verify your password:
http://fake-bank.example
```

## 📤 Sample Output

```text
------ EMAIL ANALYSIS ------

Result: Suspicious Email!

Warning Signs:
- Unknown sender
- Suspicious word found: urgent
- Suspicious word found: account blocked
- Suspicious word found: click here
- Suspicious word found: password
- Unsecured HTTP link found
- Sensitive information requested

Please check links and sender authenticity manually.
```

## 📚 Python Concepts Used

- `input()` – Takes user input.
- `if-else` – Checks conditions.
- `for` loop – Checks suspicious words.
- `lower()` – Converts text into lowercase.
- `append()` – Adds warnings to a list.
- `in` and `not in` – Checks whether a word or value exists.
- `len()` – Counts the number of warnings.

## 🔍 Common Phishing Warning Signs

- Unknown or unfamiliar email addresses.
- Urgent or threatening messages.
- Suspicious or shortened links.
- Unexpected attachments.
- Requests for passwords, OTPs, or banking details.
- Unexpected prizes or payment requests.

## ⚠️ Limitations

This project uses basic keyword and pattern matching techniques. It cannot guarantee that an email is safe or identify every phishing attack.

An unknown sender or HTTP link does not automatically indicate phishing. Users should independently verify suspicious emails through official channels.

## 🚀 Future Improvements

- Detect mismatched URLs and suspicious domains.
- Add email attachment checking.
- Develop a graphical user interface (GUI).
- Improve sender authentication checks.
- Integrate advanced phishing detection techniques.

## 🎓 Conclusion

The Phishing Email Identifier project demonstrates how Python can be used to recognize common phishing email warning signs.

It provides a basic understanding of cybersecurity, email safety, and Python programming concepts.

## 👨‍💻 Project Repository

GitHub: https://github.com/demo101-lab/CodeOrbit_Phishing-Email-Identifier

## 📄 License

This project is created for educational and learning purposes.
