# National Park Visitors Dashboard (Streamlit Workshop)

This is the source code and workshop materials for building interactive dashboards using **Streamlit**.

Participants will learn how to load, clean, reshape, and visualize a real dataset using Python, Pandas, and Altair — all from a simple and clean web app.

---

## Quick Start

### 1. Clone the repository or download this folder

```bash
git clone https://github.com/jefflinwood/streamlit-workshop.git
cd streamlit-workshop
```

### 2. Create a virtual environment and activate it

```bash
python -m venv venv
source venv/bin/activate  # On Windows: venv\Scripts\activate
```

### 3. Install the dependencies

```bash
pip install -r requirements.txt
```

### 4. Add an OPENAI_API_KEY for your environment for the LLM chat

```bash
export OPENAI_API_KEY=secretkey
```

### 5. Run the app

```bash
streamlit run app.py
```

---

## What You’ll Learn

- How to use Streamlit to build web dashboards
- Handling wide-format datasets and reshaping them using Pandas
- Sidebar filters with `selectbox` and `multiselect`
- Charts with Altair: bar charts and time series line plots
- Adding KPIs with `st.metric`
- Creating a multi-page experience with sidebar navigation
- Optional: upload a custom dataset and deploy your app

---

## Files

- `app.py`: Main Streamlit app file
- `national_park_visits.csv`: Wide-format data with visitor counts
- `Streamlit_Slides.md`: Slide deck for Streamlit

---

## About the Dataset

This dataset is based on official National Park Service visitation statistics.

**Source**:  
[Annual Visitation By Park (1979 - Last Calendar Year)](https://irma.nps.gov/Stats/SSRSReports/National%20Reports/Annual%20Visitation%20By%20Park%20(1979%20-%20Last%20Calendar%20Year))

**Steps to prepare:**

1. Exported from NPS site as Excel
2. Removed header rows and footers
3. Converted to `.csv` from Excel

---

## Deployment (Optional)

To deploy your finished dashboard:

1. Push your code to GitHub
2. Create a free account at [streamlit.io](https://streamlit.io)
3. Use the **“Deploy an App”** feature and link your repo

---
