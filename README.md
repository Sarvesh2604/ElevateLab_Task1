# ElevateLab_Task1
Task 1

🧹 Task 1 - Data Cleaning and Preprocessing

📌 Internship: Data Analyst – Elevate Labs

This project involves cleaning and preprocessing a raw dataset containing customer marketing information. The goal is to identify and fix data quality issues such as missing values, duplicates, inconsistent formatting, and incorrect data types using Python (Pandas).

---
📁 Dataset

- **File**: `marketing_campaign.csv`
- **Source**: [Kaggle - Customer Personality Analysis](https://www.kaggle.com/datasets/imakash3011/customer-personality-analysis)
- **Format**: Tab-separated CSV file containing marketing campaign data.

---
🛠 Tools Used

- Python 3.x
- Pandas
- Jupyter Notebook (optional)
- Git & GitHub

---

🔧 Cleaning Steps Performed

| Step | Description |
|------|-------------|
| ✅ Load Data | Imported the raw dataset using Pandas. |
| ✍️ Rename Columns | Renamed columns to lowercase and replaced spaces with underscores. |
| 📅 Standardize Dates | Converted `Dt_Customer` column to `datetime` format. |
| ⚠️ Handle Missing Values | Dropped rows with missing values in the `Income` column. |
| 🔁 Remove Duplicates | Removed duplicate records from the dataset. |
| 🔠 Standardize Text | Capitalized and stripped spaces from `Education` and `Marital_Status` columns. |
| 🔢 Fix Data Types | Ensured numeric fields (e.g., `Income`, `Kidhome`) were of appropriate types. |
| ➕ Feature Engineering | Created a new column `Total_Children` as the sum of `Kidhome` and `Teenhome`. |
| 💾 Save Output | Exported cleaned dataset to `cleaned_marketing_campaign.csv`. |

---

📂 Repository Structure

