
# 🛡️ SpamGuard AI

### Intelligent Message Classification Using Machine Learning & NLP

![Python](https://img.shields.io/badge/Python-3776AB?style=for-the-badge&logo=python&logoColor=white)
![Flask](https://img.shields.io/badge/Flask-000000?style=for-the-badge&logo=flask&logoColor=white)
![Scikit-Learn](https://img.shields.io/badge/Scikit--Learn-F7931E?style=for-the-badge&logo=scikitlearn&logoColor=white)
![HTML5](https://img.shields.io/badge/HTML5-E34F26?style=for-the-badge&logo=html5&logoColor=white)
![CSS3](https://img.shields.io/badge/CSS3-1572B6?style=for-the-badge&logo=css3&logoColor=white)
![Machine Learning](https://img.shields.io/badge/Machine%20Learning-AI-blueviolet?style=for-the-badge)

---

## 📌 Overview

**SpamGuard AI** is a machine learning-powered web application designed to classify English SMS messages into three distinct categories using Natural Language Processing (NLP).

Unlike traditional binary spam classifiers, SpamGuard AI distinguishes between normal messages, legitimate advertisements, and potentially fraudulent spam messages.

The application combines a Python Flask backend, a trained machine learning model, and a responsive web interface to demonstrate an end-to-end text classification workflow.

---

## 🎯 Message Classification

| Category | Description | Example |
|----------|-------------|---------|
| 🟢 Normal | Personal and legitimate transactional messages | Are you coming to college tomorrow? |
| 🟡 Advertisement | Marketing messages, discounts and promotional offers | Get 50% off on your next purchase! |
| 🔴 Spam | Suspicious messages, scams and phishing attempts | Send your OTP to claim your cash prize! |

---

## ✨ Key Features

- 🤖 Machine learning-powered message classification
- 📊 Three-category prediction system
- 🧠 Natural Language Processing using TF-IDF
- 📈 Prediction probability scores
- 🎨 Modern and responsive user interface
- 🚦 Color-coded classification results
- ⚡ Lightweight Flask backend
- 💾 Reusable trained machine learning model
- 📁 Included training dataset
- 🔑 No external API key required
- 🌐 Local execution without external AI services

---

## 🛠️ Technology Stack

| Technology | Purpose |
|------------|---------|
| Python | Core programming language |
| Flask | Backend web framework |
| HTML5 | Frontend structure |
| CSS3 | Styling and responsive design |
| Pandas | Dataset processing |
| Scikit-learn | Machine learning |
| TF-IDF | Text feature extraction |
| Multinomial Naive Bayes | Classification algorithm |
| Joblib | Model serialization |
| Git & GitHub | Version control |

---

## 🧠 Machine Learning Architecture

SpamGuard AI uses a supervised machine learning approach to perform multiclass text classification.

```mermaid
flowchart TD
    A[User Enters Message] --> B[Flask Backend]
    B --> C[TF-IDF Vectorization]
    C --> D[Multinomial Naive Bayes]
    D --> E{Classification}
    E --> F[Normal Message]
    E --> G[Advertisement]
    E --> H[Spam Message]
    F --> I[Display Prediction]
    G --> I
    H --> I
```

### How It Works

1. The user enters an SMS message through the web interface.
2. Flask receives the input message.
3. TF-IDF converts textual information into numerical features.
4. The trained Multinomial Naive Bayes model analyzes the features.
5. The model predicts the most likely message category.
6. The classification result and probability scores are displayed.

---

## 📊 Dataset

The project includes a balanced synthetic dataset stored in `messages.csv`.

| Category | Number of Messages |
|----------|-------------------:|
| Normal | 24 |
| Advertisement | 24 |
| Spam | 24 |
| **Total** | **72** |

The dataset contains original synthetic examples created for educational purposes.

### Model Training

- Dataset loading and processing
- Stratified train-test splitting
- TF-IDF feature extraction
- Multinomial Naive Bayes training
- Classification performance evaluation
- Final model training on the complete dataset
- Model serialization using Joblib

The training script generates an illustrative evaluation report using a stratified holdout.

---

## 📂 Project Structure

```text
spamguard-ai/
│
├── app.py                 # Flask backend
├── train.py               # Model training script
├── messages.csv           # Training dataset
├── model.joblib           # Generated trained model
├── requirements.txt       # Project dependencies
├── README.md              # Project documentation
├── .gitignore             # Git exclusion rules
│
├── templates/
│   └── index.html         # Web interface
│
└── static/
    └── style.css          # Application styling
```

---

## 🚀 Installation & Setup

### Prerequisites

- Python 3
- pip
- Git
- A modern web browser

### Step 1: Clone the Repository

```bash
git clone https://github.com/govindupadhyay9777/spamguard-ai.git
cd spamguard-ai
```

### Step 2: Create a Virtual Environment

```bash
python -m venv venv
```

Activate on Windows:

```bash
venv\Scripts\activate
```

Activate on Linux or macOS:

```bash
source venv/bin/activate
```

### Step 3: Install Dependencies

```bash
python -m pip install -r requirements.txt
```

### Step 4: Train the Machine Learning Model

```bash
python train.py
```

This trains the classifier, evaluates the holdout dataset and generates the `model.joblib` file.

### Step 5: Run the Application

```bash
python app.py
```

### Step 6: Open in Browser

```text
http://127.0.0.1:5000
```

---

## 🧪 Example Predictions

| Input Message | Expected Classification |
|---------------|-------------------------|
| Please send me the assignment. | Normal |
| Your appointment is confirmed. | Normal |
| Get 30% off on your next order. | Advertisement |
| Buy one pizza and get one free. | Advertisement |
| Send your bank details to claim your prize. | Spam |
| Share your OTP to receive a cash reward. | Spam |

Actual predictions may vary depending on the trained model.

---

## 📚 Skills Demonstrated

This project demonstrates practical knowledge of:

- Python programming
- Supervised machine learning
- Natural Language Processing
- Multiclass classification
- Text vectorization
- Feature extraction
- Model training and evaluation
- Model serialization
- Flask backend development
- Frontend development
- Machine learning integration with web applications
- Git and GitHub version control

---

## ⚠️ Limitations

- The current dataset contains only 72 synthetic English messages.
- Model predictions may not generalize to real-world messages.
- Prediction probability scores are not calibrated confidence estimates.
- Unsolicited advertisements may also qualify as spam.
- Message text alone cannot establish sender legitimacy or user consent.
- Holdout evaluation results are illustrative and do not represent real-world accuracy.

SpamGuard AI is an educational prototype and should not be used as a production security or fraud detection system.

Never load untrusted Joblib files or publish private SMS messages in the repository.

---

## 🔮 Future Enhancements

- [ ] Expand the dataset with independently labeled real messages
- [ ] Support Hindi and other regional languages
- [ ] Implement multilingual text classification
- [ ] Compare Logistic Regression, SVM and Random Forest
- [ ] Integrate transformer-based NLP models
- [ ] Add phishing URL detection
- [ ] Implement prediction history
- [ ] Develop an analytics dashboard
- [ ] Create a REST API
- [ ] Add automated testing
- [ ] Develop a mobile application
- [ ] Deploy the application to a cloud platform

---

## 🤝 Contributing

Contributions, suggestions and improvements are welcome.

1. Fork the repository.
2. Create a feature branch.
3. Commit your changes.
4. Push your branch.
5. Open a pull request.

---

## 👨‍💻 Developer

### Govind Upadhyay

**BCA Student | Aspiring Software Developer**

Passionate about programming, problem-solving, Machine Learning, Data Analytics and exploring emerging technologies.

**Technical Interests:**

Python • Java • C • C++ • JavaScript • HTML • CSS • SQL • Data Analytics • Machine Learning • Data Structures • Operating Systems • Software Engineering

[![GitHub](https://img.shields.io/badge/GitHub-Follow-181717?style=for-the-badge&logo=github)](https://github.com/govindupadhyay9777)

---

## ⭐ Support

If you find this project interesting or helpful, consider giving the repository a star.

**Built with Python, Machine Learning and a passion for technology.**

---

<p align="center">
  <b>SpamGuard AI — Intelligent Message Classification</b>
  <br>
  Developed by Govind Upadhyay
</p>

