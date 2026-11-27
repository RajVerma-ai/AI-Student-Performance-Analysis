🎓 AI Student Performance Analysis

<p align="center">
  <b>An Intelligent Student Performance Monitoring & Prediction System</b>
</p><p align="center">
  <img src="https://img.shields.io/badge/Python-3.x-blue?logo=python" />
  <img src="https://img.shields.io/badge/Streamlit-Dashboard-red?logo=streamlit" />
  <img src="https://img.shields.io/badge/Machine-Learning-orange" />
  <img src="https://img.shields.io/badge/NLP-Text%20Analysis-purple" />
  <img src="https://img.shields.io/badge/Status-Active-success" />
</p>---

📌 About The Project

AI Student Performance Analysis is an interactive data analytics dashboard developed using Python, Machine Learning, Natural Language Processing (NLP), and Streamlit.

The system analyzes student academic performance, attendance, examination results, and feedback to generate meaningful insights.

It helps identify students who may need academic support through data visualization, performance prediction, and sentiment analysis.

✨ Key Features

- 📊 Interactive Student Performance Dashboard
- 👨‍🎓 Total Student and Academic Statistics
- 📈 Subject-wise Examination Results
- 📅 Academic Year, Grade and Gender Filters
- 🏆 Best Performing Students
- 🤖 Machine Learning-based Performance Risk Prediction
- 💬 NLP-based Student Feedback Sentiment Analysis
- 💡 AI-based Insights and Recommendations
- 📋 Individual Student Profiles
- 📥 Student Performance Report Download (CSV)

🛠️ Technologies Used

Technology| Purpose
Python| Core Programming
Streamlit| Interactive Dashboard
Pandas| Data Processing
Plotly| Data Visualization
Scikit-learn| Machine Learning
Joblib| Model Loading
TextBlob| Sentiment Analysis
CSV| Dataset Storage

📂 Project Structure

AI-Student-Performance-Analysis/
│
├── README.md
│
└── AI_Student_Performance_Analysis_Redesigned/
    │
    ├── app.py
    ├── requirements.txt
    ├── README.md
    │
    ├── data/
    │   ├── students.csv
    │   ├── processed_students.csv
    │   ├── feedback.csv
    │   └── sentiment_results.csv
    │
    ├── models/
    │   └── performance_model.pkl
    │
    └── src/
        ├── generate_dataset.py
        ├── data_preprocessing.py
        ├── nlp_analysis.py
        ├── train_model.py
        └── README.md

⚙️ Installation & Setup

Follow these steps to run the project on your computer.

1. Clone the Repository

git clone https://github.com/RajVerma-ai/AI-Student-Performance-Analysis.git

2. Open the Project Directory

cd AI-Student-Performance-Analysis

Then enter the application folder:

cd AI_Student_Performance_Analysis_Redesigned

3. Install Required Libraries

python -m pip install -r requirements.txt

4. Run the Streamlit Application

python -m streamlit run app.py

🌐 How to Open the Dashboard (Important)

After running the command, Streamlit starts a local server.

You will see a message similar to:

You can now view your Streamlit app in your browser.

Local URL: http://localhost:8501

Open this address in your web browser:

http://localhost:8501

⚠️ If Localhost Is Not Working

If you see "ERR_CONNECTION_REFUSED", follow these steps:

1. Open VS Code.
2. Open the project folder.
3. Select Terminal → New Terminal.
4. Make sure the terminal is inside "AI_Student_Performance_Analysis_Redesigned".
5. Run:

python -m streamlit run app.py

6. Wait until Streamlit displays the Local URL.
7. Open "http://localhost:8501" again.

Important Notes:

- Keep the VS Code terminal open while using the dashboard.
- If the Streamlit server stops, localhost will stop working.
- Press "Ctrl + C" in the terminal to stop the server.
- Localhost is a local development address. It is not a permanent public website link.

☁️ Public Deployment

To make the dashboard accessible to other people through a public link, deploy it using Streamlit Community Cloud.

General deployment steps:

1. Push the complete project to GitHub.
2. Open "Streamlit Community Cloud" (https://share.streamlit.io/).
3. Sign in using your GitHub account.
4. Select the "AI-Student-Performance-Analysis" repository.
5. Select the "main" branch.
6. Set the application file path to:

AI_Student_Performance_Analysis_Redesigned/app.py

7. Deploy the application.

After successful deployment, Streamlit will provide a public application URL.

Note: Deployment requires the repository files and dependencies to be available and correctly configured.

🧠 Machine Learning Module

The project uses a trained machine learning model to analyze student academic indicators and predict performance risk categories.

The dashboard displays student-level predictions to help identify students who may require additional academic attention.

💬 NLP Sentiment Analysis

Natural Language Processing is used to analyze student feedback with TextBlob.

Feedback is classified into three sentiment categories:

- 😊 Positive
- 😐 Neutral
- 😞 Negative

The dashboard displays sentiment statistics and feedback records.

📊 Dashboard Modules

1. Student Performance Overview
2. Academic Performance Analytics
3. Student Count Visualization
4. Subject-wise Examination Results
5. Best Marks and Attendance Analysis
6. Student Details
7. AI-based Performance Prediction
8. NLP Student Feedback Analysis
9. AI Insights and Recommendations
10. Student Profiles
11. Top 5 Student Performers
12. Download Student Report

🎯 Project Objectives

- Analyze student academic performance.
- Monitor student attendance and examination results.
- Identify students who may need academic support.
- Predict student performance risk using Machine Learning.
- Understand student feedback through NLP.
- Present useful academic insights through interactive visualizations.

🚀 Future Improvements

- Cloud-based dashboard deployment.
- Real-time student data integration.
- Improved predictive model performance.
- Advanced academic analytics.
- Additional interactive visualizations.
