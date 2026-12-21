# Phishing Email Identifier 🛡️

## 📌 Project Overview
The **Phishing Email Identifier** is a simple Python-based project that helps identify suspicious emails by checking common phishing indicators.

It analyzes the sender's email address, subject, and message to detect warning signs such as unknown senders, urgent language, suspicious links, and requests for sensitive information.

## 🎯 Objectives
- Identify suspicious email senders.
- Detect common phishing keywords.
- Identify suspicious URLs and shortened links.
- Detect requests for passwords and banking details.
- Display warnings to help users recognize potential phishing emails.

## 🛠️ Technologies Used
- **Programming Language:** Python
- **Concepts:** Strings, Lists, Loops, Conditional Statements
- **Libraries:** No external libraries required.

## ⚙️ Features
1. **Sender Verification:** Checks whether the sender is present in a predefined trusted sender list.
2. **Keyword Detection:** Identifies suspicious words such as "urgent", "immediately", and "verify your account".
3. **Link Detection:** Checks for HTTP links and shortened URLs.
4. **Sensitive Information Detection:** Identifies requests for passwords and banking details.
5. **Warning Messages:** Displays detected warning signs and an email analysis result.

## 📂 Project Structure

```text
Phishing-Email-Identifier/
│
├── phishing_identifier.py
└── README.md
```

## 🚀 How to Run the Project

### Step 1: Clone the Repository

```bash
git clone YOUR_GITHUB_REPOSITORY_URL
```

### Step 2: Open the Project Folder

```bash
cd Phishing-Email-Identifier
```

### Step 3: Run the Python Program

```bash
python phishing_identifier.py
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

## 📚 Concepts Learned
- Python input and output
- String operations
- Lists and list methods
- For loops
- If-else conditions
- Logical operators
- Basic email security awareness

## 🔮 Future Improvements
- Detect mismatched links and suspicious domains.
- Add email attachment analysis.
- Implement a graphical user interface (GUI).
- Improve sender authentication checks.
- Integrate threat-intelligence services.

## ⚠️ Limitations
This project uses basic keyword and pattern matching. It cannot confirm whether an email is genuinely malicious or detect every phishing attempt.

An unfamiliar sender or HTTP link does not automatically mean an email is phishing. Always verify suspicious emails through official channels.

## 🎓 Conclusion
The Phishing Email Identifier demonstrates how Python can be used to recognize common phishing indicators. It helps beginners understand basic cybersecurity concepts and develop safer email habits.

## 👨‍💻 Author
**Your Name**

## 📄 License
This project is available for educational purposes.
