# EduRank Analyzer

A Python project to analyze **global universities and countries** using data from two CSV files:
- `capitals.csv` → Country details (name, capital, continent, etc.)
- `universities.csv` → University details (rank, degrees, cost, score, etc.)

This project provides functions to explore, rank, and compare universities by country and continent.

---

## 🚀 Features
- **File Reading**: Load and process `capitals.csv` and `universities.csv`.
- **Country Lookup**: Find country details by name.
- **University Codes**: Extract all university codes.
- **Distinct Sets**: Get unique countries and continents represented in the dataset.
- **Ranking**:
  - Top international rank per country
  - Top national rank per country
- **Scores**:
  - Average score of universities in a country
  - Relative score compared to the best in the continent
- **Capital Matching**: List universities associated with their country’s capital.
- **Study Planning**:
  - Find universities offering all required degrees within a budget
  - Plan study across two universities with moving costs considered

---

## 📂 Project Structure
├── capitals.csv
├── universities.csv
├── rank.py   # main logic file
└── README.md

