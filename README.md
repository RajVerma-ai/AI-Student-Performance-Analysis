🎓 AI Student Performance Analysis

<p align="center">
  <b>An intelligent student performance monitoring and analysis system powered by Python, Machine Learning, NLP and Streamlit.</b>
</p><p align="center">
  <img src="https://img.shields.io/badge/Python-3.x-blue?logo=python" />
  <img src="https://img.shields.io/badge/Streamlit-App-red?logo=streamlit" />
  <img src="https://img.shields.io/badge/Machine-Learning-orange" />
  <img src="https://img.shields.io/badge/NLP-Text%20Analysis-purple" />
  <img src="https://img.shields.io/badge/Status-Active-success" />
</p>---

📌 About the Project

AI Student Performance Analysis is a data-driven dashboard designed to monitor, analyze, and predict student academic performance.

The project combines data analysis, machine learning, and Natural Language Processing (NLP) to provide meaningful insights into student results, attendance, academic performance, and feedback sentiment.

It helps identify students who may need academic support and presents important performance indicators through an interactive dashboard.

✨ Key Features

- 📊 Interactive Dashboard – Visual representation of student performance.
- 👨‍🎓 Student Analytics – Total students, attendance, average score, and pass rate.
- 📈 Subject-wise Analysis – Compare examination results across subjects.
- 🏆 Top Performers – Identify students with the best academic performance.
- 📅 Dynamic Filters – Filter student data by academic year, grade, and gender.
- 🤖 Machine Learning Prediction – Predict student performance risk categories.
- 💬 NLP Sentiment Analysis – Analyze student feedback as positive, negative, or neutral.
- 💡 AI-based Insights – Highlight weak performance and attendance-related concerns.
- 📋 Student Details – View individual student performance information.
- 📥 Report Download – Download student performance reports.

🛠️ Technologies Used

Technology| Purpose
Python| Core programming language
Streamlit| Interactive dashboard
Pandas| Data processing and analysis
Plotly| Interactive data visualization
Scikit-learn| Machine learning
Joblib| Model loading
TextBlob| Sentiment analysis
CSV| Dataset storage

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

1. Clone the Repository

git clone https://github.com/RajVerma-ai/AI-Student-Performance-Analysis.git

2. Open the Project Folder

cd AI-Student-Performance-Analysis
cd AI_Student_Performance_Analysis_Redesigned

3. Install Dependencies

python -m pip install -r requirements.txt

4. Run the Application

python -m streamlit run app.py

5. Open in Browser

Streamlit will provide a local URL, usually:

http://localhost:8501

🧠 Machine Learning & NLP

Machine Learning

The project uses a trained machine learning model to analyze student-related academic indicators and predict performance risk categories.

The dashboard presents the prediction results to help identify students who may require additional academic attention.

Natural Language Processing

TextBlob is used to analyze student feedback and classify its sentiment into:

- 😊 Positive
- 😐 Neutral
- 😞 Negative

The sentiment results help summarize student feedback.

📊 Dashboard Modules

1. Student Performance Overview
2. Academic Performance Analytics
3. Subject-wise Examination Results
4. Best Student & Attendance Analysis
5. Student Details
6. AI Performance Prediction
7. NLP Feedback Analysis
8. AI Insights & Recommendations
9. Student Profiles
10. Performance Report Download

🎯 Project Objective

The main objective is to make student performance analysis more interactive and data-driven.

By combining visualization, machine learning, and NLP, the system aims to help understand academic trends, identify potential performance issues, and support better academic decision-making.

👨‍💻 Developer

Raj Verma

- 🎓 BCA – Data Science & Artificial Intelligence
- 💻 Interested in Data Science, Machine Learning, and Data Analytics
- 🐙 GitHub: "RajVerma-ai" (https://github.com/RajVerma-ai)

⭐ Support

If you find this project useful, consider giving the repository a ⭐ on GitHub.

---

<p align="center">
  <b>Built with ❤️ using Python, Machine Learning & Streamlit</b>
</p>
