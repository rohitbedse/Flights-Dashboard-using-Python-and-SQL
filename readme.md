# ✈️ Flights Analytics Dashboard using Python & SQL

## 📌 Overview
This project demonstrates an end-to-end **data ingestion and analytics workflow** using Python and MySQL, followed by an interactive dashboard built with Streamlit.  
It simulates a real-world scenario where raw flight data is ingested into a relational database, managed via CRUD operations, analyzed using Pandas, and visualized through a web-based dashboard.

---

## 🛠️ Tech Stack
- **Python**
- **Pandas**
- **SQLAlchemy**
- **MySQL**
- **Streamlit**
- **Pandas Profiling**

---

## 📂 Project Structure
```

rohitbedse-flights-dashboard-using-python-and-sql/
│
├── app.py                    # Streamlit dashboard
├── CRUD.py                   # CRUD operations on MySQL tables
├── dbhelper.py               # SQLAlchemy engine & DB connection logic
├── test.py                   # EDA & Pandas Profiling
│
├── data_ingestion/
│   └── data_ingestion.py     # CSV → Python → MySQL ingestion
│
├── requirements.txt
├── README.md
└── .gitignore

````

---

## ⚙️ Project Components

### 1️⃣ Data Ingestion
- Reads raw flight data from CSV files
- Performs basic data cleaning and schema alignment
- Loads structured data into MySQL using **SQLAlchemy engine**

> This module focuses on **data ingestion** and can be extended into a full ETL pipeline with advanced transformations.

---

### 2️⃣ Database Operations (CRUD)
- Create new flight records
- Read and query flight data
- Update existing records
- Delete records safely
- Clean separation of database logic using helper functions

---

### 3️⃣ Exploratory Data Analysis (EDA)
- Performed data exploration using Pandas
- Used **Pandas Profiling** to analyze:
  - Missing values
  - Data distributions
  - Outliers
  - Feature correlations
- Helped validate data quality before visualization

---

### 4️⃣ Streamlit Dashboard
- Interactive dashboard built using Streamlit
- Displays key flight metrics and trends
- Fetches live data from MySQL
- Enables easy exploration of stored flight data

---

## 🚀 How to Run the Project

### 1. Clone the repository
```bash
git clone <repository-url>
cd rohitbedse-flights-dashboard-using-python-and-sql
````

### 2. Install dependencies

```bash
pip install -r requirements.txt
```

### 3. Configure Database

Update MySQL credentials inside `dbhelper.py`.

### 4. Run Data Ingestion

```bash
python data_ingestion/data_ingestion.py
```

### 5. Launch Streamlit Dashboard

```bash
streamlit run app.py
```

---

## 🎯 Learning Outcomes

* Python–SQL integration using SQLAlchemy
* Building data ingestion pipelines
* Implementing CRUD operations in MySQL
* Practical EDA using Pandas Profiling
* Developing interactive dashboards with Streamlit

---

## 🔮 Future Enhancements

* Convert ingestion into a full ETL pipeline
* Add data validation and logging
* Integrate ML models for flight delay prediction
* Deploy dashboard on cloud platforms (AWS / GCP)

---

## 👤 Author

**Rohit Bedse**
Aspiring Data Scientist | Python | SQL | Machine Learning
