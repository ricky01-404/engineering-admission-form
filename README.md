
# 🎓 Engineering Admission Analytics Dashboard

A comprehensive Engineering Admission Analytics Dashboard developed using  **Python, Streamlit, MySQL, Pandas, and Plotly** . The system provides real-time visualization and analysis of student admission data stored in a MySQL database.

## 🚀 Features

### Admission Management

* Student admission data storage
* MySQL database integration
* Real-time data retrieval
* Search student records

### Interactive Dashboard

* Total Applications KPI
* Average Marks Analysis
* Highest & Lowest Marks
* Popular Branch Identification

### Advanced Filters

* Gender Filter
* Course Filter
* Marks Range Filter
* Student Search Functionality

### Data Visualization

* Applications by Branch (Bar Chart)
* Gender Distribution (Pie Chart)
* Marks Distribution (Histogram)
* Average Marks by Branch
* Performance Category Analysis
* Branch vs Gender Comparison
* Marks Spread Analysis (Box Plot)
* Top 10 Students Analysis

### Additional Features

* Download Filtered Data as CSV
* Interactive Data Tables
* Real-Time Analytics
* Responsive Dashboard Layout

---

## 🛠️ Technologies Used

* Python
* Streamlit
* MySQL
* Pandas
* Plotly
* XAMPP

---

## 📂 Database Structure

### Database Name

```sql
engineering_admission
```

### Table Name

```sql
applications
```

### Columns

```text
id
full_name
email
phone
gender
dob
address
course
marks
created_at
```

---

## 📊 Dashboard Analytics

The dashboard provides:

* Admission trends analysis
* Branch popularity analysis
* Gender distribution insights
* Student performance categorization
* Academic score analysis
* Top performer identification
* Interactive filtering and reporting

---

## ⚙️ Installation

### Clone Repository

```bash
git clone https://github.com/yourusername/engineering-admission-dashboard.git
cd engineering-admission-dashboard
```

### Install Dependencies

```bash
pip install -r requirements.txt
```

### Configure Database

Update MySQL credentials inside:

```python
app.py
```

```python
host="127.0.0.1"
user="root"
password=""
database="engineering_admission"
port=3307
```

### Run Dashboard

```bash
streamlit run app.py
```

---

## 📈 Project Workflow

1. Student admission data is stored in MySQL.
2. Streamlit fetches records from the database.
3. Pandas processes and filters data.
4. Plotly generates interactive visualizations.
5. Users analyze admissions through an interactive dashboard.

---

## 🎯 Learning Outcomes

* Database Connectivity with MySQL
* Data Analysis using Pandas
* Interactive Dashboard Development
* Data Visualization using Plotly
* Streamlit Application Development
* Business Intelligence Concepts

---

## 👨‍💻 Author

Developed as a data analytics and database visualization project using Streamlit and MySQL.
