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



---

## 🛠️ Functions Overview
- `readFiles(UniFileName, capitalsFileName)` → Load CSVs into dictionaries
- `findCountryByName(countryName, countries)` → Get country details
- `getAllCodes(allUnivs)` → Return all university codes
- `getDistinctCountries(allUnivs)` → Unique countries
- `getDistinctContinents(allUnivs)` → Unique continents
- `getTopIntRank(countryName, allUnivs)` → Best international rank
- `getTopNatRank(countryName, allUnivs)` → Best national rank
- `getAvgScore(countryName, allUnivs)` → Average score
- `getRelativeScoreContinent(countryName, allUnivs)` → Relative score vs continent
- `getUnivWithCapital(countryName, allUnivs)` → Universities linked to capital
- `studyInOnePlace(countryName, degrees, budget, allUnivs)` → Universities covering all degrees within budget
- `studyInTwoPlaces(firstCode, firstDegree, secondCode, secondDegree, budget, allUnivs)` → Plan study across two universities

---

## ▶️ Usage
```bash
python rank.py

Find country by name: ('India', 'New Delhi', 'Asia')
All Codes: dict_keys(['JDBS', 'OTTE', ...])
Distinct Countries: {'USA', 'Japan', 'Germany', ...}
Int Rank: (1, 'University of Berlin')
Nat Rank: (2, 'Tokyo University')
Avg score: 87.5
Relative Score of Continent: 92.3
Study in one place: ['OTTE']
Study in two Places: True


