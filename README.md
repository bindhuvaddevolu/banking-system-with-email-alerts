# 🏦 Banking System with Email Alerts

A Python-based **online banking system** that simulates core banking operations and automatically sends **email alerts** for all transactions.

---

## ✨ Features
- 🔑 **User Login** with account number & PIN  
- 💰 **Balance Inquiry** – check current balance  
- 💸 **Withdraw Money** – withdraw cash securely  
- 💵 **Deposit Money** – deposit into account  
- 🔄 **Fund Transfer** – transfer to another account  
- 📜 **Transaction History** (under development)  
- 📧 **Automatic Email Alerts** for:
  - Balance check  
  - Withdrawals  
  - Deposits  
  - Transfers (both sender & receiver)  

---

## 📧 Email Notification System
- Uses **SMTP (Gmail)** to send alerts  
- Subject + Body are **auto-generated** for each transaction  
- Secure login using **Gmail App Password** (not normal Gmail password)  

---

## 🛠 Tech Stack
- **Python 3**  
- **Logging Module** → logs all activities into `app.log`  
- **SMTP (smtplib, email.mime)** → email sending  
- **Module**:
  - `send_single_email.py` → sends transaction alerts  

---

## 🚀 How to Run

1. **Clone this repo**:
   ```bash
   git clone https://github.com/your-username/banking-system-with-email-alerts.git
   cd banking-system-with-email-alerts
2.Install dependencies:📂 Project Structure
banking-system-with-email-alerts/
│── main.py                # Main banking system
│── send_single_email.py   # Single transaction alerts
│── app.log                # Log file (auto-generated)
│── README.md              # Documentation
│── requirements.txt       # Dependencies

📸 Sample Output

Banking System Menu

Welcome to Codegnan Online Banking with Email Alerts
1. Balance
2. Withdraw
3. Deposit
4. Transfer
5. History
6. Exit

pip install -r requirements.txt
Configure Gmail & App Password:

Open send_single_email.py

Replace:

sender_email = "yourmail@gmail.com"
sender_password = "your-app-password"


⚠️ Use a Google App Password, not your real Gmail password.

Run the project:

python main.py
Email Alert Example

Subject: Withdrawal Alert
Body: Your account was debited by 500. Remaining balance: 9500

📝 Future Enhancements

Add full transaction history

Monthly statement emails

GUI using Tkinter/Flask

Encrypt PINs for security

👩‍💻 Developed by: Vaddevolu Hima Bindhu
