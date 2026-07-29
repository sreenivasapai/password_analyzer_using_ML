# 🔐 Password Strength Analyzer

A machine learning-based web application that evaluates password strength and classifies passwords as **Weak, Medium, or Strong**. The application helps users create secure passwords by analyzing different password characteristics and providing instant feedback.

---

# 📖 Overview

Password security is one of the most important aspects of cybersecurity. Weak passwords can easily be guessed or cracked through brute-force or dictionary attacks.

This project uses Machine Learning to predict password strength based on password features and provides users with an easy-to-use web interface.

---

# 🎯 Objectives

- Analyze password strength
- Predict Weak, Medium, or Strong passwords
- Improve password security awareness
- Demonstrate Machine Learning in Cybersecurity

---

# ✨ Features

- Password Strength Prediction
- Machine Learning Model
- Web-based User Interface
- Instant Results
- Lightweight Flask Application

---

# 🛠️ Technologies Used

| Technology | Purpose |
|------------|----------|
| Python | Programming Language |
| Flask | Web Framework |
| Scikit-learn | Machine Learning |
| Pickle | Model Serialization |
| HTML | Frontend |
| CSS | Styling |
| Jinja2 | Template Rendering |

---

# 📂 Project Structure

```
Password-Strength-Analyzer/
│
├── templates/
│   └── index.html
│
├── app.py
├── model_train.py
├── password_model.pkl
├── README.md
└── .gitignore
```

---

# ⚙️ How It Works

1. User enters a password.
2. The password is converted into numerical features.
3. The trained machine learning model analyzes the password.
4. The application predicts the password strength.
5. The result is displayed instantly.

---

# 🤖 Machine Learning Model

The model is trained using Scikit-learn.

Typical workflow:

- Data Collection
- Data Preprocessing
- Feature Extraction
- Model Training
- Model Evaluation
- Model Saving using Pickle

The trained model is stored as:

```
password_model.pkl
```

---

# 🚀 Installation

Clone the repository

```bash
git clone https://github.com/yourusername/Password-Strength-Analyzer.git
```

Move into the project

```bash
cd Password-Strength-Analyzer
```

Install dependencies

```bash
pip install flask scikit-learn pandas numpy
```

Run the application

```bash
python app.py
```

Open

```
http://127.0.0.1:5000
```

---

# 📸 Screenshots

Add screenshots here:

- Home Page
- Password Input
- Weak Password Prediction
- Medium Password Prediction
- Strong Password Prediction

---

# 📈 Future Enhancements

- Password Suggestions
- Password Generator
- Dark Mode
- Entropy Calculation
- Breached Password Detection
- Multi-language Support

---

# 📚 Skills Demonstrated

- Python Programming
- Flask Development
- Machine Learning
- Cybersecurity Fundamentals
- Password Security
- Model Deployment
- Web Development

---

# 👨‍💻 Author

**Sreenivasa Pai**

MCA Cybersecurity

Amrita Vishwa Vidyapeetham

GitHub: https://github.com/sreenivasapai

---

## ⭐ Star this repository if you found it useful!