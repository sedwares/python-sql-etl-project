# Python ETL Pipeline with SQL Analytics

This project demonstrates an end-to-end ETL workflow using:

- **Python + Pandas** for data cleaning and transformation  
- **SQLite** as a lightweight SQL database (no extra setup needed)  
- **SQL queries** for analytics and KPI calculation  

You can later swap SQLite for PostgreSQL or another database.

---

## 📂 Project Structure

- `data/sales_raw.csv` – Example raw input data  
- `src/etl.py` – ETL pipeline (extract → transform → load)  
- `src/db.py` – Database helper functions  
- `sql/analytics_queries.sql` – Example analytical queries  
- `requirements.txt` – Dependencies  

---

## ▶️ How to Run

```bash
pip install -r requirements.txt
python src/etl.py
