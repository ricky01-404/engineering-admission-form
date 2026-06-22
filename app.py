import streamlit as st
import pandas as pd
import mysql.connector
import plotly.express as px

# --------------------------------------------------
# PAGE CONFIG
# --------------------------------------------------

st.set_page_config(
    page_title="Engineering Admission Analytics Dashboard",
    page_icon="🎓",
    layout="wide"
)

# --------------------------------------------------
# DATABASE CONNECTION
# --------------------------------------------------

try:
    conn = mysql.connector.connect(
        host="127.0.0.1",
        user="root",
        password="",
        database="engineering_admission",
        port=3307
    )

    cursor = conn.cursor(dictionary=True)
    cursor.execute("SELECT * FROM applications")
    data = cursor.fetchall()

    df = pd.DataFrame(data)

except Exception as e:
    st.error(f"Database Error: {e}")
    st.stop()

if df.empty:
    st.warning("No records found in applications table.")
    st.stop()

# --------------------------------------------------
# DATA CLEANING
# --------------------------------------------------

df["marks"] = pd.to_numeric(df["marks"], errors="coerce")

df["performance"] = pd.cut(
    df["marks"],
    bins=[0, 60, 75, 90, 100],
    labels=[
        "Needs Improvement",
        "Average",
        "Good",
        "Excellent"
    ]
)

# --------------------------------------------------
# SIDEBAR FILTERS
# --------------------------------------------------

st.sidebar.title("🎯 Dashboard Filters")

selected_gender = st.sidebar.multiselect(
    "Select Gender",
    options=df["gender"].unique(),
    default=df["gender"].unique()
)

selected_course = st.sidebar.multiselect(
    "Select Course",
    options=df["course"].unique(),
    default=df["course"].unique()
)

marks_range = st.sidebar.slider(
    "Marks Range",
    int(df["marks"].min()),
    int(df["marks"].max()),
    (
        int(df["marks"].min()),
        int(df["marks"].max())
    )
)

search_student = st.sidebar.text_input(
    "🔍 Search Student"
)

# --------------------------------------------------
# FILTER DATA
# --------------------------------------------------

filtered_df = df[
    (df["gender"].isin(selected_gender))
    &
    (df["course"].isin(selected_course))
    &
    (df["marks"] >= marks_range[0])
    &
    (df["marks"] <= marks_range[1])
]

if search_student:
    filtered_df = filtered_df[
        filtered_df["full_name"].str.contains(
            search_student,
            case=False,
            na=False
        )
    ]

# --------------------------------------------------
# HEADER
# --------------------------------------------------

st.title("🎓 Engineering Admission Analytics Dashboard")

st.markdown(
    "Real-Time Admission Analytics using Streamlit + MySQL"
)

st.divider()

# --------------------------------------------------
# KPI CARDS
# --------------------------------------------------

col1, col2, col3, col4, col5 = st.columns(5)

col1.metric(
    "📄 Applications",
    len(filtered_df)
)

col2.metric(
    "📊 Avg Marks",
    round(filtered_df["marks"].mean(), 2)
)

col3.metric(
    "🏆 Highest",
    round(filtered_df["marks"].max(), 2)
)

col4.metric(
    "📉 Lowest",
    round(filtered_df["marks"].min(), 2)
)

popular_branch = (
    filtered_df["course"]
    .value_counts()
    .idxmax()
)

col5.metric(
    "🔥 Popular Branch",
    popular_branch
)

st.divider()

# --------------------------------------------------
# ROW 1
# --------------------------------------------------

c1, c2 = st.columns(2)

with c1:

    st.subheader("📚 Applications by Branch")

    course_data = (
        filtered_df.groupby("course")
        .size()
        .reset_index(name="count")
    )

    fig1 = px.bar(
        course_data,
        x="course",
        y="count"
    )

    st.plotly_chart(
        fig1,
        use_container_width=True
    )

with c2:

    st.subheader("👨‍🎓 Gender Distribution")

    gender_data = (
        filtered_df.groupby("gender")
        .size()
        .reset_index(name="count")
    )

    fig2 = px.pie(
        gender_data,
        names="gender",
        values="count",
        hole=0.4
    )

    st.plotly_chart(
        fig2,
        use_container_width=True
    )

# --------------------------------------------------
# ROW 2
# --------------------------------------------------

c3, c4 = st.columns(2)

with c3:

    st.subheader("📈 Marks Distribution")

    fig3 = px.histogram(
        filtered_df,
        x="marks",
        nbins=10
    )

    st.plotly_chart(
        fig3,
        use_container_width=True
    )

with c4:

    st.subheader("🏫 Average Marks by Branch")

    avg_marks = (
        filtered_df.groupby("course")["marks"]
        .mean()
        .reset_index()
    )

    fig4 = px.bar(
        avg_marks,
        x="course",
        y="marks"
    )

    st.plotly_chart(
        fig4,
        use_container_width=True
    )

# --------------------------------------------------
# PERFORMANCE
# --------------------------------------------------

st.subheader("⭐ Performance Categories")

performance_data = (
    filtered_df.groupby("performance")
    .size()
    .reset_index(name="count")
)

fig5 = px.bar(
    performance_data,
    x="performance",
    y="count"
)

st.plotly_chart(
    fig5,
    use_container_width=True
)

# --------------------------------------------------
# BRANCH VS GENDER
# --------------------------------------------------

st.subheader("📊 Branch vs Gender")

branch_gender = (
    filtered_df.groupby(
        ["course", "gender"]
    )
    .size()
    .reset_index(name="count")
)

fig6 = px.bar(
    branch_gender,
    x="course",
    y="count",
    color="gender",
    barmode="group"
)

st.plotly_chart(
    fig6,
    use_container_width=True
)

# --------------------------------------------------
# BOX PLOT
# --------------------------------------------------

st.subheader("📦 Marks Spread Analysis")

fig7 = px.box(
    filtered_df,
    y="marks",
    color="gender"
)

st.plotly_chart(
    fig7,
    use_container_width=True
)

# --------------------------------------------------
# TOP STUDENTS
# --------------------------------------------------

st.subheader("🏆 Top 10 Students")

top_students = (
    filtered_df.sort_values(
        by="marks",
        ascending=False
    )
    .head(10)
)

fig8 = px.bar(
    top_students,
    x="full_name",
    y="marks"
)

st.plotly_chart(
    fig8,
    use_container_width=True
)

# --------------------------------------------------
# INSIGHTS
# --------------------------------------------------

st.subheader("📌 Key Insights")

st.success(
    f"""
    Total Applications: {len(filtered_df)}

    Most Popular Branch: {popular_branch}

    Highest Marks: {filtered_df['marks'].max()}

    Average Marks: {round(filtered_df['marks'].mean(),2)}
    """
)

# --------------------------------------------------
# DOWNLOAD CSV
# --------------------------------------------------

csv = filtered_df.to_csv(index=False)

st.download_button(
    "📥 Download Filtered Data",
    csv,
    "applications.csv",
    "text/csv"
)

# --------------------------------------------------
# TABLE
# --------------------------------------------------

st.subheader("📋 Application Records")

st.dataframe(
    filtered_df,
    use_container_width=True
)

cursor.close()
conn.close()