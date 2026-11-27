from pathlib import Path
from html import escape
import joblib
import pandas as pd
import streamlit as st
import plotly.express as px
import plotly.graph_objects as go

# ----------------------------- CONFIG -----------------------------
BASE_DIR = Path(__file__).resolve().parent
DATA_DIR = BASE_DIR / "data"
MODEL_PATH = BASE_DIR / "models" / "performance_model.pkl"
SUBJECTS = ["Mathematics", "English", "Science", "Computer", "Social_Studies"]
SUBJECT_LABELS = {
    "Mathematics": "Maths", "English": "English", "Science": "Science",
    "Computer": "Computer", "Social_Studies": "Social Studies"
}
PALETTE = ["#5120a8", "#25bfd0", "#d64be2", "#45cbb4", "#e5bd32"]

st.set_page_config(
    page_title="AI Student Performance Dashboard",
    page_icon="🎓",
    layout="wide",
    initial_sidebar_state="collapsed",
)

# ----------------------------- PREMIUM PURPLE THEME -----------------------------
st.markdown("""
<style>
@import url('https://fonts.googleapis.com/css2?family=DM+Sans:wght@400;500;600;700;800&display=swap');
:root {
  --purple:#351078; --purple-dark:#1d064c; --purple-mid:#5420a5;
  --violet:#8d43dc; --ink:#302747; --muted:#858096;
  --line:#e8e3f1; --surface:#ffffff; --canvas:#f5f3fb;
}
html, body, [class*="css"] {font-family:'DM Sans',sans-serif;}
.stApp {background:linear-gradient(135deg,#f8f7fc 0%,#f0eef9 100%);color:var(--ink);}
header[data-testid="stHeader"] {background:transparent;height:0;}
.block-container {max-width:1450px;padding:0 1.35rem 2.2rem;}
#MainMenu,footer {visibility:hidden;}
[data-testid="stToolbar"] {right:1rem;}
.topbar {
  background:linear-gradient(100deg,#1b0649 0%,#310875 58%,#4b168d 100%);
  color:#fff;border-radius:0 0 13px 13px;padding:13px 22px;
  margin:0 0 16px;box-shadow:0 5px 18px rgba(37,9,82,.16);
  display:flex;align-items:center;justify-content:space-between;gap:12px;
}
.brand {font-size:17px;font-weight:800;letter-spacing:.1px;line-height:1.2;}
.brand-sub {font-size:9px;color:#d8c8f3;margin-top:4px;letter-spacing:.55px;}
.top-nav {display:flex;align-items:center;gap:18px;color:#e9ddfb;font-size:14px;}
.top-meta {font-size:9px;color:#e7dcfa;text-align:right;line-height:1.7;}
.eyebrow {font-size:9px;font-weight:800;color:#8b7aa9;letter-spacing:.8px;text-transform:uppercase;margin:0 0 5px;}
.section-title {font-size:15px;font-weight:800;color:#34244f;margin:12px 0 10px;}
.panel,.metric-card,.student-card,.mini-person {
  background:#fff;border:1px solid var(--line);border-radius:12px;
  box-shadow:0 3px 13px rgba(43,22,82,.045);
}
.panel {padding:13px 14px;margin-bottom:12px;}
.panel h3 {font-size:13px;font-weight:800;color:#33264d;margin:0 0 9px;}
.panel-sub {font-size:9px;color:#9891a6;margin-top:-5px;margin-bottom:8px;}
.metric-card {padding:12px 13px;min-height:76px;position:relative;overflow:hidden;}
.metric-card:before {content:"";position:absolute;left:0;top:0;bottom:0;width:3px;background:linear-gradient(180deg,#5720ad,#a34ce1);}
.metric-label {font-size:9px;color:#858096;font-weight:700;letter-spacing:.2px;}
.metric-value {font-size:23px;color:#33205f;font-weight:800;margin-top:5px;line-height:1.1;}
.metric-foot {font-size:8px;color:#9690a3;margin-top:4px;}
.student-card {padding:10px 7px;text-align:center;min-height:124px;}
.avatar {width:43px;height:43px;border-radius:50%;margin:0 auto 6px;display:flex;align-items:center;justify-content:center;font-size:22px;border:2px solid #e8def8;background:#f0eaff;}
.student-name {font-size:10px;font-weight:700;color:#3a3150;white-space:nowrap;overflow:hidden;text-overflow:ellipsis;}
.student-meta {font-size:8px;color:#8b8699;margin-top:3px;}
.student-score {font-size:16px;font-weight:800;color:#5422a4;margin-top:6px;}
.mini-person {padding:9px 6px;text-align:center;min-height:105px;}
.mini-person .avatar {width:38px;height:38px;font-size:20px;}
.rank-row {margin:8px 0 10px;}
.rank-head {display:flex;justify-content:space-between;gap:8px;font-size:9px;color:#554d67;margin-bottom:5px;}
.rank-track {height:6px;background:#eeeaf5;border-radius:8px;overflow:hidden;}
.rank-fill {height:6px;border-radius:8px;background:linear-gradient(90deg,#4c1b9d,#26c4d3);}
div[data-testid="stSelectbox"] label,div[data-testid="stMultiSelect"] label {font-size:9px;font-weight:700;color:#6d657e;}
.stSelectbox [data-baseweb="select"] > div {border-radius:8px;border-color:#e4deef;background:#fff;min-height:34px;}
.stButton>button,.stDownloadButton>button {
  background:linear-gradient(100deg,#42118f,#6730b2);color:#fff;border:0;
  border-radius:8px;font-weight:700;box-shadow:0 3px 8px rgba(66,17,143,.15);
}
.stButton>button:hover,.stDownloadButton>button:hover {background:#6332b2;color:#fff;border:0;}
div[data-testid="stDataFrame"] {border:1px solid #e9e5f2;border-radius:9px;overflow:hidden;}
div[data-testid="stAlert"] {border-radius:9px;}
div[data-testid="stMetric"] {background:#fff;border:1px solid #e9e4f1;border-radius:10px;padding:9px 11px;}
div[data-testid="stMetric"] label {color:#777087;font-size:9px;}
div[data-testid="stMetric"] [data-testid="stMetricValue"] {color:#38216d;font-weight:800;}
hr {border-color:#e8e3f0;margin:1rem 0;}
.js-plotly-plot .plotly .modebar {display:none!important;}
div[data-testid="stPlotlyChart"] {margin:0!important;}
.stDownloadButton>button {width:100%;}
@media(max-width:900px) {
  .block-container{padding:0 .8rem 1.5rem;}
  .topbar{padding:12px 14px;}
  .brand{font-size:15px;}
  .top-nav{gap:10px;}
  .metric-value{font-size:20px;}
}
@media(max-width:600px) {
  .top-meta,.top-nav{display:none;}
  .metric-card{min-height:70px;padding:10px;}
  .metric-value{font-size:18px;}
}
</style>
""", unsafe_allow_html=True)

# ----------------------------- DATA -----------------------------
@st.cache_data
def load_csv(path: Path):
    if path.exists():
        try:
            return pd.read_csv(path)
        except Exception:
            return pd.DataFrame()
    return pd.DataFrame()

@st.cache_resource
def load_model(path: Path):
    if path.exists():
        try:
            return joblib.load(path)
        except Exception:
            return None
    return None

df = load_csv(DATA_DIR / "students.csv")
if df.empty:
    df = load_csv(DATA_DIR / "processed_students.csv")
feedback_df = load_csv(DATA_DIR / "feedback.csv")
sentiment_df = load_csv(DATA_DIR / "sentiment_results.csv")
model = load_model(MODEL_PATH)

if df.empty:
    st.error("Student dataset nahi mila. `data/students.csv` file check karein.")
    st.stop()

required_columns = ["Student_ID", "Name", "Gender", "Grade", "Attendance", *SUBJECTS, "Average", "Result", "Grade_Result"]
missing = [column for column in required_columns if column not in df.columns]
if missing:
    st.error("Dataset mein required columns missing hain: " + ", ".join(missing))
    st.stop()

for column in ["Attendance", *SUBJECTS, "Average"]:
    df[column] = pd.to_numeric(df[column], errors="coerce")

# A stable avatar palette keeps cards visually consistent without changing student records.
AVATARS = ["👨🏻‍🎓", "👩🏻‍🎓", "👨🏽‍🎓", "👩🏽‍🎓", "🧑🏻‍🎓", "👩🏼‍🎓"]
AVATAR_BACKGROUNDS = ["#efe8ff", "#e3f7f7", "#fff1df", "#e9efff", "#fce8f3", "#e9f7e9"]

def avatar_for(index):
    return AVATARS[index % len(AVATARS)], AVATAR_BACKGROUNDS[index % len(AVATAR_BACKGROUNDS)]

def safe(value):
    return escape(str(value))

def chart_layout(fig, height=245, legend=True):
    fig.update_layout(
        height=height, margin=dict(t=7, b=8, l=8, r=8),
        paper_bgcolor="rgba(0,0,0,0)", plot_bgcolor="rgba(0,0,0,0)",
        font=dict(family="DM Sans, sans-serif", color="#554d67", size=10),
        legend=dict(font=dict(size=9), orientation="h" if legend else "v",
                    y=1.08 if legend else .5, x=0),
    )
    return fig

def render_metric(label, value, foot, icon=""):
    st.markdown(
        f"<div class='metric-card'><div class='metric-label'>{icon} {safe(label)}</div>"
        f"<div class='metric-value'>{safe(value)}</div><div class='metric-foot'>{safe(foot)}</div></div>",
        unsafe_allow_html=True
    )

def render_rankings(data, column, accent):
    if data.empty:
        st.caption("No student records for the selected filters.")
        return
    for _, student in data.iterrows():
        value = float(student[column]) if pd.notna(student[column]) else 0
        width = max(0, min(value, 100))
        st.markdown(
            f"<div class='rank-row'><div class='rank-head'><b>{safe(student['Name'])}</b>"
            f"<span>{value:.1f}%</span></div><div class='rank-track'>"
            f"<div class='rank-fill' style='width:{width}%;background:{accent}'></div></div></div>",
            unsafe_allow_html=True
        )

def render_person_card(student, index, compact=False):
    avatar, bg = avatar_for(index)
    css_class = "mini-person" if compact else "student-card"
    score = float(student["Average"]) if pd.notna(student["Average"]) else 0
    attendance = float(student["Attendance"]) if pd.notna(student["Attendance"]) else 0
    st.markdown(
        f"<div class='{css_class}'><div class='avatar' style='background:{bg}'>{avatar}</div>"
        f"<div class='student-name'>{safe(student['Name'])}</div>"
        f"<div class='student-meta'>{safe(student['Grade'])}</div>"
        f"<div class='student-score'>{score:.1f}%</div>"
        f"<div class='student-meta'>Attendance {attendance:.0f}% · Grade {safe(student['Grade_Result'])}</div></div>",
        unsafe_allow_html=True
    )

# ----------------------------- HEADER -----------------------------
st.markdown("""
<div class="topbar">
  <div><div class="brand">✦ Jasper Elite School</div><div class="brand-sub">STUDENT PERFORMANCE DASHBOARD</div></div>
  <div class="top-nav"><span>♧</span><span>▷</span><span>⚙</span><span>☼</span></div>
  <div class="top-meta">Last updated just now &nbsp; · &nbsp; Signed in as <b>Principal</b></div>
</div>
""", unsafe_allow_html=True)

# ----------------------------- FILTERS + TOP SNAPSHOT -----------------------------
top_left, top_mid, top_right = st.columns([0.78, 1.25, 1.85], gap="medium")
with top_left:
    years = sorted(df["Year"].dropna().astype(str).unique().tolist()) if "Year" in df.columns else ["2026-27"]
    selected_year = st.selectbox("Select Year", years, index=0)
    grades = ["All Grades"] + sorted(df["Grade"].dropna().astype(str).unique().tolist())
    selected_grade = st.selectbox("Select Grade", grades)
    genders = ["All"] + sorted(df["Gender"].dropna().astype(str).unique().tolist())
    selected_gender = st.selectbox("Gender", genders)

filtered = df.copy()
if "Year" in filtered.columns:
    filtered = filtered[filtered["Year"].astype(str) == str(selected_year)]
if selected_grade != "All Grades":
    filtered = filtered[filtered["Grade"].astype(str) == selected_grade]
if selected_gender != "All":
    filtered = filtered[filtered["Gender"].astype(str) == selected_gender]

count = len(filtered)
avg_attendance = float(filtered["Attendance"].mean()) if count else 0
avg_score = float(filtered["Average"].mean()) if count else 0
pass_rate = float((filtered["Result"].astype(str).str.lower() == "pass").mean() * 100) if count else 0

with top_mid:
    st.markdown("<div class='eyebrow'>Academic snapshot</div>", unsafe_allow_html=True)
    m1, m2 = st.columns(2, gap="small")
    with m1:
        render_metric("Student Count", f"{count:,}", "Students in selected filters", "♙")
    with m2:
        render_metric("Student Attendance", f"{avg_attendance:.1f}%", "Average attendance", "◷")
    st.markdown(
        f"<div style='display:flex;justify-content:space-between;gap:8px;padding:8px 4px 0;font-size:9px;color:#777087'>"
        f"<span>Student Count: <b style='color:#5420a5'>{count:,}</b></span>"
        f"<span>Exam Average: <b style='color:#5420a5'>{avg_score:.1f}%</b></span>"
        f"<span>Pass Rate: <b style='color:#5420a5'>{pass_rate:.1f}%</b></span></div>",
        unsafe_allow_html=True
    )
with top_right:
    st.markdown("<div class='eyebrow'>Student highlights</div>", unsafe_allow_html=True)
    best_marks_preview = filtered.nlargest(2, "Average")
    best_att_preview = filtered.nlargest(2, "Attendance")
    cards = []
    if not best_marks_preview.empty:
        cards.append(("Best in Marks", best_marks_preview.iloc[0]))
    if not best_att_preview.empty:
        cards.append(("Best in Attendance", best_att_preview.iloc[0]))
    if cards:
        pcols = st.columns(len(cards), gap="small")
        for col, (heading, person) in zip(pcols, cards):
            with col:
                st.markdown(f"<div class='panel' style='padding:8px 10px;margin-bottom:0'><div class='eyebrow'>{heading}</div>", unsafe_allow_html=True)
                render_person_card(person, int(person.name) if isinstance(person.name, int) else 0, compact=True)
                st.markdown("</div>", unsafe_allow_html=True)
    else:
        st.info("No student highlights available.")

# ----------------------------- MAIN ANALYTICS GRID -----------------------------
st.markdown("<div class='section-title'>📊 Academic Performance Overview</div>", unsafe_allow_html=True)
left, right = st.columns([1.28, 1], gap="medium")
with left:
    with st.container():
        st.markdown("<div class='panel'><h3>◉ Student Count</h3><div class='panel-sub'>Distribution across grade levels</div>", unsafe_allow_html=True)
        grade_counts = filtered["Grade"].value_counts().sort_index().rename_axis("Grade").reset_index(name="Students")
        if not grade_counts.empty:
            fig = px.pie(
                grade_counts, names="Grade", values="Students", hole=.66,
                color_discrete_sequence=PALETTE
            )
            fig.update_traces(
                textposition="inside", textinfo="percent", hole=.66,
                marker=dict(line=dict(color="#fff", width=3)),
                textfont=dict(size=10, color="#fff")
            )
            fig.update_layout(
                height=235, margin=dict(t=0, b=0, l=0, r=0),
                paper_bgcolor="rgba(0,0,0,0)", plot_bgcolor="rgba(0,0,0,0)",
                legend=dict(orientation="v", x=1.0, y=.5, font=dict(size=9))
            )
            st.plotly_chart(fig, use_container_width=True, config={"displayModeBar": False})
        else:
            st.info("No grade data for the selected filters.")
        st.markdown("</div>", unsafe_allow_html=True)

    st.markdown("<div class='panel'><h3>▥ Examination Results</h3><div class='panel-sub'>Pass, average and fail performance by subject</div>", unsafe_allow_html=True)
    exam_rows = []
    for subject in SUBJECTS:
        vals = filtered[subject].dropna()
        exam_rows.append({
            "Subject": SUBJECT_LABELS[subject],
            "Pass": int((vals >= 50).sum()),
            "Average": float(vals.mean()) if len(vals) else 0,
            "Fail": int((vals < 50).sum())
        })
    exam_df = pd.DataFrame(exam_rows)
    if count:
        fig2 = go.Figure()
        for col, color in [("Pass", "#4b16a4"), ("Average", "#26c5d3"), ("Fail", "#e8a51c")]:
            fig2.add_trace(go.Bar(x=exam_df["Subject"], y=exam_df[col], name=col, marker_color=color))
        fig2.update_layout(
            barmode="group", height=255, margin=dict(t=10, b=8, l=8, r=5),
            paper_bgcolor="rgba(0,0,0,0)", plot_bgcolor="rgba(0,0,0,0)",
            font=dict(family="DM Sans", size=9, color="#554d67"),
            legend=dict(orientation="h", y=1.1, x=0, font=dict(size=9)),
            yaxis=dict(title="", gridcolor="#eee9f4", zeroline=False),
            xaxis=dict(title="", tickfont=dict(size=9))
        )
        st.plotly_chart(fig2, use_container_width=True, config={"displayModeBar": False})
    else:
        st.info("No examination data available.")
    st.markdown("</div>", unsafe_allow_html=True)

with right:
    r1, r2 = st.columns(2, gap="small")
    with r1:
        st.markdown("<div class='panel'><h3>🏆 Best in Marks</h3>", unsafe_allow_html=True)
        render_rankings(filtered.nlargest(3, "Average"), "Average", "linear-gradient(90deg,#4c1b9d,#a34ce1)")
        st.markdown("</div>", unsafe_allow_html=True)
    with r2:
        st.markdown("<div class='panel'><h3>◷ Best in Attendance</h3>", unsafe_allow_html=True)
        render_rankings(filtered.nlargest(3, "Attendance"), "Attendance", "linear-gradient(90deg,#26c5d3,#4c1b9d)")
        st.markdown("</div>", unsafe_allow_html=True)

    st.markdown("<div class='panel'><h3>👨‍🎓 Student Details</h3>", unsafe_allow_html=True)
    if count:
        detail = filtered.nlargest(3, "Average")
        detail_cols = st.columns(3, gap="small")
        for index, (col, (_, student)) in enumerate(zip(detail_cols, detail.iterrows())):
            with col:
                render_person_card(student, index, compact=True)
    else:
        st.caption("No student details available.")
    st.markdown("</div>", unsafe_allow_html=True)

    st.markdown("<div class='panel'><h3>◉ Average Score</h3><div class='panel-sub'>Average marks by selected subjects</div>", unsafe_allow_html=True)
    if count:
        gauge_cols = st.columns(3, gap="small")
        for col, subject, color in zip(gauge_cols, ["English", "Mathematics", "Science"], ["#4b16a4", "#5420a5", "#28b9d4"]):
            value = float(filtered[subject].mean()) if filtered[subject].notna().any() else 0
            with col:
                gauge = go.Figure(go.Indicator(
                    mode="gauge+number", value=value,
                    number={"suffix": "%", "font": {"size": 14, "color": "#34205e"}},
                    gauge={
                        "axis": {"range": [0, 100], "visible": False},
                        "bar": {"color": color, "thickness": .23},
                        "bgcolor": "#eeeaf5", "borderwidth": 0,
                        "steps": [{"range": [0, 100], "color": "#eeeaf5"}]
                    }
                ))
                gauge.update_layout(height=118, margin=dict(t=4, b=0, l=1, r=1), paper_bgcolor="rgba(0,0,0,0)")
                st.plotly_chart(gauge, use_container_width=True, config={"displayModeBar": False})
                st.markdown(f"<div style='text-align:center;font-size:9px;color:#777184;margin-top:-15px'>{SUBJECT_LABELS[subject]}</div>", unsafe_allow_html=True)
    else:
        st.caption("No score data available.")
    st.markdown("</div>", unsafe_allow_html=True)

# ----------------------------- AI PREDICTION -----------------------------
st.markdown("---")
st.markdown("<div class='section-title'>🤖 AI-Based Student Performance Prediction</div>", unsafe_allow_html=True)
if model is not None and count:
    student_ids = filtered["Student_ID"].astype(str).tolist()
    selected_id = st.selectbox("Select Student for AI Analysis", student_ids, key="prediction_student")
    student = filtered[filtered["Student_ID"].astype(str) == selected_id].iloc[0]
    features = ["Attendance", "Average", *SUBJECTS]
    try:
        prediction = model.predict(pd.DataFrame([student[features].to_dict()]))[0]
        p1, p2, p3 = st.columns(3)
        p1.metric("Student", student["Name"])
        p2.metric("Average Score", f"{student['Average']:.1f}%")
        p3.metric("Attendance", f"{student['Attendance']:.0f}%")
        if prediction == "High Risk":
            st.error("High Risk — Student needs immediate academic support.")
        elif prediction == "Moderate Risk":
            st.warning("Moderate Risk — Student needs focused improvement.")
        else:
            st.success("Low Risk — Student performance is currently satisfactory.")
    except Exception as exc:
        st.warning(f"Prediction could not be generated. Model/features mismatch: {exc}")
else:
    st.info("ML model ya filtered student data available nahi hai. `models/performance_model.pkl` check karein.")

# ----------------------------- NLP FEEDBACK -----------------------------
st.markdown("---")
st.markdown("<div class='section-title'>🧠 NLP Student Feedback Analysis</div>", unsafe_allow_html=True)
if not sentiment_df.empty and {"Sentiment", "Feedback", "Student_ID"}.issubset(sentiment_df.columns):
    n1, n2 = st.columns([1, 1.2], gap="medium")
    counts = sentiment_df["Sentiment"].value_counts().rename_axis("Sentiment").reset_index(name="Count")
    with n1:
        sentiment_fig = px.pie(
            counts, names="Sentiment", values="Count", hole=.62,
            color="Sentiment",
            color_discrete_map={"Positive": "#20b486", "Negative": "#e66b66", "Neutral": "#e8ad25"}
        )
        sentiment_fig.update_layout(
            height=240, margin=dict(t=5, b=5, l=5, r=5),
            paper_bgcolor="rgba(0,0,0,0)", legend=dict(font=dict(size=9))
        )
        st.plotly_chart(sentiment_fig, use_container_width=True, config={"displayModeBar": False})
    with n2:
        st.markdown("<div class='panel'><h3>Sentiment Summary</h3>", unsafe_allow_html=True)
        s1, s2, s3 = st.columns(3)
        for col, label in zip([s1, s2, s3], ["Positive", "Neutral", "Negative"]):
            value = int(counts.loc[counts["Sentiment"] == label, "Count"].sum())
            col.metric(label, value)
        st.markdown("</div>", unsafe_allow_html=True)
    st.markdown("**Student Feedback Records**")
    st.dataframe(sentiment_df[["Student_ID", "Feedback", "Sentiment"]], hide_index=True, use_container_width=True, height=230)
else:
    st.info("Sentiment results nahi mile. `src/nlp_analysis.py` run karke analysis generate kar sakte hain.")

# ----------------------------- INSIGHTS -----------------------------
st.markdown("---")
st.markdown("<div class='section-title'>💡 AI-Based Student Insights & Recommendations</div>", unsafe_allow_html=True)
if count:
    weak = filtered[(filtered["Average"] < 50) | (filtered["Attendance"] < 60)].copy()
    low_att = filtered[filtered["Attendance"] < 75]
    subject_avg = filtered[SUBJECTS].mean()
    weakest, strongest = subject_avg.idxmin(), subject_avg.idxmax()
    a, b, c = st.columns(3)
    a.metric("Students Requiring Support", len(weak))
    b.metric("Low Attendance", len(low_att))
    c.metric("Students Analysed", count)
    insight_data = pd.DataFrame({
        "Subject": [SUBJECT_LABELS[s] for s in SUBJECTS],
        "Average Marks": [subject_avg[s] for s in SUBJECTS]
    })
    insight_fig = px.bar(
        insight_data, x="Subject", y="Average Marks",
        color="Average Marks", color_continuous_scale="Purples", range_y=[0, 100]
    )
    insight_fig.update_layout(
        height=260, margin=dict(t=8, b=8), paper_bgcolor="rgba(0,0,0,0)",
        plot_bgcolor="rgba(0,0,0,0)", coloraxis_showscale=False,
        font=dict(family="DM Sans", size=9, color="#554d67")
    )
    st.plotly_chart(insight_fig, use_container_width=True, config={"displayModeBar": False})
    if len(weak):
        st.warning(f"{len(weak)} students need additional academic support.")
    else:
        st.success("No students currently meet the weak-student criteria.")
    st.info(f"More academic practice recommended in {SUBJECT_LABELS[weakest]} (average {subject_avg[weakest]:.1f}%).")
    st.success(f"Best performing subject is {SUBJECT_LABELS[strongest]} ({subject_avg[strongest]:.1f}%).")
    if len(low_att):
        st.warning(f"Attendance improvement is recommended for {len(low_att)} students.")
    st.markdown("**Students Requiring Attention**")
    if not weak.empty:
        st.dataframe(
            weak[["Student_ID", "Name", "Grade", "Attendance", "Average", "Grade_Result"]],
            hide_index=True, use_container_width=True
        )
        chosen = st.selectbox("Individual Student Suggestions", weak["Student_ID"].astype(str).tolist(), key="suggestion_student")
        student = weak[weak["Student_ID"].astype(str) == chosen].iloc[0]
        weak_subjects = [SUBJECT_LABELS[x] for x in SUBJECTS if student[x] < 50]
        st.markdown(
            f"**{safe(student['Name'])}** · {safe(student['Grade'])} · "
            f"Average {student['Average']:.1f}% · Attendance {student['Attendance']:.0f}%"
        )
        tips = []
        if student["Attendance"] < 75:
            tips.append("Improve attendance and attend regular classes.")
        if student["Average"] < 50:
            tips.append("Follow a daily study schedule and practise previous questions.")
        if weak_subjects:
            tips.append("Give additional attention to: " + ", ".join(weak_subjects) + ".")
        for tip in tips:
            st.write("• " + tip)
    else:
        st.info("No students found in the attention group.")
else:
    st.info("No student data available for insights.")

# ----------------------------- PROFILES & TOP FIVE -----------------------------
st.markdown("---")
st.markdown("<div class='section-title'>🎓 Student Profiles</div>", unsafe_allow_html=True)
if count:
    profiles = filtered.nlargest(3, "Average")
    profile_cols = st.columns(3)
    for index, (col, (_, student)) in enumerate(zip(profile_cols, profiles.iterrows())):
        with col:
            render_person_card(student, index)
    st.markdown("### 🏆 Top 5 Student Performers")
    st.dataframe(
        filtered.nlargest(5, "Average")[["Student_ID", "Name", "Grade", "Average", "Attendance", "Grade_Result"]],
        hide_index=True, use_container_width=True
    )
else:
    st.info("No student profiles available.")

# ----------------------------- DOWNLOAD -----------------------------
st.markdown("---")
st.markdown("<div class='section-title'>📥 Download Student Report</div>", unsafe_allow_html=True)
if count:
    st.download_button(
        "⬇ Download Student Report (CSV)",
        data=filtered.to_csv(index=False).encode("utf-8-sig"),
        file_name="student_performance_report.csv",
        mime="text/csv"
    )
else:
    st.caption("No records available to download.")

st.markdown(
    "<div style='text-align:center;color:#9993a7;font-size:10px;padding:22px 0 5px'>"
    "AI-Based Student Performance Analysis System &nbsp; · &nbsp; Powered by Python, Streamlit, Pandas & Plotly"
    "</div>",
    unsafe_allow_html=True
)
