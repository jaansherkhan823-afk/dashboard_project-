# 🎵 Spotify Tracks EDA Dashboard

**Course:** Exploratory Data Analysis  
**Instructor:** Ali Hassan Sherazi  
**Dataset ID:** 70154626 — Spotify Tracks Dataset  

---

## 📁 Project Structure

```
dashboard_project/
├── data/
│   └── [your_spotify_csv_file.csv]   ← exact Kaggle filename, do NOT rename
├── notebooks/
│   └── analysis.ipynb
├── app.py          ← main Streamlit dashboard
├── charts.py       ← all 10 chart functions
├── filters.py      ← data loading, cleaning & filtering
├── requirements.txt
└── README.md
```

---

## ⚙️ Setup & Run

```bash
# 1. Create virtual environment
python -m venv venv

# 2. Activate (Windows)
venv\Scripts\activate

# 3. Install dependencies
pip install -r requirements.txt

# 4. Run the dashboard
streamlit run app.py
```

Open your browser at **http://localhost:8501**

---

## 📊 Charts Included

| # | Chart Type   | Insight Shown                          |
|---|-------------|----------------------------------------|
| 1 | Pie Chart    | Top genre proportional distribution    |
| 2 | Histogram    | Popularity score frequency             |
| 3 | Line Chart   | Tempo trend across tracks              |
| 4 | Bar Chart    | Average popularity by genre            |
| 5 | Scatter Plot | Energy vs Danceability (by popularity) |
| 6 | Box Plot     | Energy spread across genres            |
| 7 | Heatmap      | Feature correlation matrix             |
| 8 | Area Chart   | Loudness trend across tracks           |
| 9 | Count Plot   | Explicit vs non-explicit count         |
|10 | Violin Plot  | Valence (mood) distribution by genre   |

---

## 🔍 Filters

- **Search** — keyword search across all columns  
- **Genre** — multi-select filter  
- **Popularity Range** — numeric slider  
- **Musical Key** — multi-select  
- **Explicit Content** — dropdown (All / Explicit / Non-Explicit)  
- **Reset Button** — clears all filters  

---

## 💡 Key Insights

- Most tracks cluster in the **40–70 popularity range**
- **Dance-pop and pop** genres show the highest average popularity
- **Energy and danceability** have a moderate positive correlation
- **Explicit tracks** are a minority but tend to have higher energy
- **Valence** (mood) varies greatly — some genres lean consistently happier
