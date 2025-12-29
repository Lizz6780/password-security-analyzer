🔐 Password Security Analyzer

This project is a simple and educational web application built to understand how password security works in real systems.

It simulates how passwords are analyzed for strength and helps users improve weak passwords by suggesting stronger alternatives, similar to what modern browsers like Google Chrome do.

The focus of this project is security awareness, not hacking.


💡 What This Project Does

Allows a user to log in and test passwords

Analyzes the entered password for common weaknesses

Shows realistic progress and analysis stages

Suggests stronger password alternatives when needed

Safely stores only hashed values (never plain-text passwords)

Demonstrates ethical and secure password-handling practices

This project is built purely for learning and demonstration purposes.


🚀 Features

Login system using Flask

Password strength analysis simulation

Google-style strong password suggestions

Regex-based password rules

bcrypt hashing for secure handling

Clean UI with progress animation

SQLite database (generated locally)


🛠 Technologies Used

Python & Flask – backend logic

HTML, CSS, JavaScript – frontend interface

SQLite – lightweight local database

bcrypt – secure password hashing


password_manager/
├── app.py
├── templates/
│   ├── login.html
│   └── dashboard.html
├── static/
│   └── style.css
├── .gitignore
└── README.md


How to Run the Project

Step 1: Install required packages
pip install flask bcrypt

Step 2: Start the application
python app.py

Step 3: Open the app in your browser
http://127.0.0.1:5000

Step 4: Demo Login
Username: admin
Password: admin123


🔐 Security & Privacy Notes

Passwords entered for testing are never stored in plain text

Only bcrypt-hashed values are saved for audit purposes

The database file (users.db) is created locally and not uploaded to GitHub

No real password cracking or brute-force attacks are performed

This project follows ethical security practices.


⚠ Disclaimer

This application is created only for educational use.
It does not perform hacking, cracking, or unauthorized access of any kind.

🎓 What I Learned From This Project

How password security works in real applications

Why storing plain-text passwords is dangerous

How bcrypt hashing protects sensitive data

Using regex to enforce password rules

Building a full-stack application with Flask

Using Git and GitHub for version control


🚧 Possible Future Improvements

Password strength meter

Entropy calculation

User registration with hashed passwords

Admin-only dashboard for statistics

Rate limiting and logging


👤 Author
Liji varghese
B.Tech Computer Science & Engineering
