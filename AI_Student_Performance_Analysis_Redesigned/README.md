# AI-Based Student Performance Analysis System

A Streamlit-based student analytics dashboard with academic filters, grade distribution, subject-wise examination results, student highlights, individual student profiles, ML-based academic risk prediction, NLP feedback sentiment analysis, AI-style insights, and CSV report download.

## Project structure

```text
AI_Student_Performance_Analysis_Redesigned/
├── app.py
├── requirements.txt
├── README.md
├── data/
│   ├── students.csv
│   ├── processed_students.csv
│   ├── feedback.csv
│   └── sentiment_results.csv
├── models/
│   └── performance_model.pkl
└── src/
    ├── generate_dataset.py
    ├── data_preprocessing.py
    ├── nlp_analysis.py
    └── train_model.py
```

## Run on Windows (VS Code / PowerShell)

1. Extract the ZIP file.
2. Open the extracted `AI_Student_Performance_Analysis_Redesigned` folder in VS Code.
3. Open **Terminal → New Terminal**. Confirm the terminal is inside the folder containing `app.py`.
4. (Recommended) Create and activate a virtual environment:

   ```powershell
   py -m venv .venv
   .\.venv\Scripts\Activate.ps1
   ```

   If PowerShell blocks activation, use Command Prompt or run the install/run commands below with `py -m` without activating the environment.

5. Install the dependencies:

   ```powershell
   py -m pip install --upgrade pip
   py -m pip install -r requirements.txt
   ```

6. Start the dashboard:

   ```powershell
   py -m streamlit run app.py
   ```

7. Open the **Local URL** shown in the terminal, normally `http://localhost:8501`.

> Use `py -m streamlit run app.py` rather than `streamlit run app.py`. This runs Streamlit through the same Python installation where the dependencies were installed and avoids the common “streamlit is not recognized” PowerShell error.

## Optional: regenerate project assets

Run these commands from the project root (the folder containing `app.py`) only if you want to regenerate the supplied data/model files:

```powershell
py src/data_preprocessing.py
py src/nlp_analysis.py
py src/train_model.py
```

The supplied student dataset, sentiment results, and trained model are already included. You do not need to retrain the model just to launch the dashboard.

## Main dashboard sections

- Academic snapshot and Year / Grade / Gender filters
- Student count by grade and examination results by subject
- Best in Marks and Best in Attendance
- Student detail cards and average subject score gauges
- ML-based student performance risk prediction
- NLP feedback sentiment summary and records
- AI-based insights and recommendations
- Student profiles, Top 5 performers, and CSV report download
