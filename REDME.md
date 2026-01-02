# Hospital Patient Analysis Dashboard

## Project Overview
This project analyzes hospital patient data to gain insights into:
- Average length of stay by medical condition
- Patient outcome distribution (Recovered / Stable)
- Readmission patterns
- Treatment cost and patient satisfaction

The project is implemented using Python for analysis, SQL for queries, and Power BI for visualization.

---

## Project Structure

Hospital_Patient_Analysis/
├─ data/
│  └─ hospital_data.csv
│
├─ python/
│  └─ analysis.py
│
├─ sql/
│  └─ hospital_queries.sql
│
├─ Power_BI/
│  └─ hospital_dashboard.pbix
│
└─ README.md


---

## Tools & Technologies
- Python (Pandas)
- SQL (MySQL)
- Power BI Desktop
- VS Code
- Git & GitHub

---

## Analysis Details

### Python Analysis
- Load and clean hospital patient dataset
- Calculate average length of stay
- Analyze readmission count
- Analyze patient outcome distribution
- Calculate average treatment cost and satisfaction

### SQL Analysis
- Create hospital database schema
- Insert patient data
- Perform aggregation queries
- Analyze condition-wise statistics

### Power BI Dashboard
- KPI Cards:
  - Average Treatment Cost
  - Average Patient Satisfaction
  - Average Length of Stay
- Bar Chart:
  - Average Length of Stay by Condition
- Column Chart:
  - Readmission Count
- Pie Chart:
  - Patient Outcome Distribution
- Slicers:
  - Condition
  - Gender

---

## How to Run the Project

### Python
```bash
cd python
python analysis.py 
