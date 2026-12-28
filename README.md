 # PhishSense 🔐

### A Smart Phishing Awareness and Detection Platform

## 📌 About the Project

PhishSense is a web-based cybersecurity awareness application designed to help users understand and identify potentially suspicious messages.

It analyzes message content using rule-based techniques to identify common phishing warning signs, explains the detected indicators, and provides educational resources to improve cybersecurity awareness.

The application also includes an interactive cyber quiz and a progress dashboard to help users track their learning activities.

## 🎯 Project Objective

The main objective of PhishSense is to:

- Help users recognize common phishing warning signs.
- Explain why a message may be suspicious.
- Improve cybersecurity awareness through educational content.
- Test cybersecurity knowledge through interactive quizzes.
- Track learning activities and quiz performance.

## ✨ Features

1. **Message Analyzer**
   - Analyzes text messages for common phishing warning signs.
   - Identifies risk levels: Low, Suspicious, and High.
   - Explains the detected warning signs.

2. **Learning Centre**
   - Provides educational content about phishing.
   - Explains common phishing techniques and warning signs.

3. **Cyber Quiz**
   - Includes an interactive cybersecurity quiz.
   - Calculates scores and provides feedback.
   - Saves quiz results in the database.

4. **My Progress**
   - Displays message analysis statistics.
   - Shows quiz performance.
   - Provides charts to visualize learning activity.

5. **Data Storage**
   - Uses SQLite to store message analysis and quiz history.


## 🛠️ Technologies Used

### Frontend
- HTML
- CSS
- JavaScript
- Chart.js

### Backend
- Python
- Flask

### Database
- SQLite

### Development Tools
- Visual Studio Code
- Git
- GitHub

## 📂 Project Structure

```text
PhishSense/
│
├── app/
│   ├── routes/
│   │   ├── analysis.py
│   │   ├── quiz.py
│   │   └── progress.py
│   │
│   ├── services/
│   │   ├── analyzer.py
│   │   └── database.py
│   │
│   ├── static/
│   │   ├── css/
│   │   │   └── style.css
│   │   └── js/
│   │       └── app.js
│   │
│   ├── templates/
│   │   └── index.html
│   │
│   └── __init__.py
│
├── instance/          # Local database storage
├── tests/
├── run.py
├── requirements.txt
└── README.md
```
  

## ⚙️ Installation and Setup

### 1. Clone the Repository

```bash
git clone https://github.com/samruddhij1401-ui/PhishSense.git
```

### 2. Navigate to the Project Folder

```bash
cd PhishSense
```

### 3. Create a Virtual Environment

```bash
python -m venv .venv
```

### 4. Activate the Virtual Environment

For Windows PowerShell:

```powershell
.\.venv\Scripts\Activate.ps1
```

### 5. Install Dependencies

```bash
pip install -r requirements.txt
```

## 🚀 How to Run

After completing the installation steps, run the following command:

```bash
python run.py
```

Open your web browser and visit:

```text
http://127.0.0.1:5000
```

PhishSense will now be running locally on your computer.

## 🔗 API Endpoints

| Method | Endpoint | Description |
|---|---|---|
| POST | `/api/analyze` | Analyzes a message and identifies warning signs. |
| POST | `/api/quiz/submit` | Saves the user's quiz result. |
| GET | `/api/progress` | Retrieves learning and activity statistics. |

The application uses JSON to exchange data between the frontend and backend.

## ⚠️ Limitations

- PhishSense uses rule-based techniques to identify common phishing warning signs.
- It may not detect every phishing message.
- Some legitimate messages may be classified as suspicious.
- The risk level is an educational indication, not a guarantee of message safety.
- Users should independently verify suspicious links, requests, and senders.

PhishSense is an educational project designed to improve phishing awareness and cybersecurity knowledge.

## 🔮 Future Improvements

Some planned improvements for future versions include:

- Improving phishing detection accuracy.
- Adding URL analysis to identify potentially malicious links.
- Exploring machine learning-based phishing detection.
- Adding more cybersecurity learning modules and quizzes.
- Improving the progress dashboard with additional analytics.
- Adding more test cases and automated testing.

## 👩‍💻 Author

**Samruddhi Jadhav**

B.Tech – Artificial Intelligence and Data Science

K. K. Wagh Institute of Engineering Education and Research, Nashik

- GitHub: https://github.com/samruddhij1401-ui
- Project Repository: https://github.com/samruddhij1401-ui/PhishSense

---

⭐ If you find this project interesting, consider giving the repository a star!