---
layout: cover 
theme: default 
class: text-center
---


# Streamlit for Interactive Dashboards

### Jeff Linwood
### jlinwood@gmail.com
---

# Where We Are Going

- A clean, interactive dashboard using **Streamlit**
- Filtering and exploring a **wide-format dataset**
- Metrics, bar charts, line charts
- Sidebar-driven **navigation**
- Optional: deploy your app to the web

---

# Who This Is For

- Python developers with some Pandas knowledge
- Data analysts, developers, or data scientists
- No knowledge of web development required

---

# Tools We'll Use

- **Streamlit** for web UI
- **Pandas** for data wrangling (could also use Polars, Databricks, Snowflake, etc.)
- **Altair** for charts
- **Sidebar nav** for a multipage feel

---

# Sample Dataset

### National Park Visitors (Wide Format)

| Park Name    | 2021      | 2022      | 2023      |
| ------------ | --------- | --------- | --------- |
| Yellowstone  | 4,861,000 | 3,290,000 | 3,848,000 |
| Grand Canyon | 2,897,098 | 3,563,050 | 4,732,000 |

- Easy to visualize
- Time series friendly
- Wide to long transformation using melt

Download from:
https://irma.nps.gov/Stats/SSRSReports/National%20Reports/Annual%20Visitation%20By%20Park%20(1979%20-%20Last%20Calendar%20Year)

Convert from Excel to CSV
---

# Turning the Data into a Dashboard

- Streamlit basics
- Load and reshape data (wide to long)
- Sidebar filters

- Altair bar charts
- Key metrics (KPIs)
- Tabs for chart + table

---

# Step-by-Step

1. Read in a wide-format CSV
2. Use `melt()` to convert to long format
3. Add sidebar filters for year and park
4. Create bar chart with Altair
5. Display metrics: total visitors, top park

---

# Reading in a Wide Format CSV
```python
df = pd.read_csv("national_park_visits.csv", thousands=',')

```
---

# Data Cleaning

```python
df = df.drop(columns=['Average'], errors='ignore')
df = df.dropna(axis='columns', how='all')
```

---

# Transform from Wide to Long

```python
df_long = df.melt(id_vars=["Park Name"], 
                  var_name="Year", 
                  value_name="Visitors")

# Cleaning
df_long["Visitors"] = df_long["Visitors"].fillna(0).astype(int)
df_long["Year"] = df_long["Year"].astype(int)
```

# Sidebar Filters

```python
selected_year = st.sidebar.selectbox("Select Year", years)
selected_parks = st.sidebar.multiselect("Select Park(s)", parks)
```

---

# Bar Chart with Altair

```python
alt.Chart(filtered_df).mark_bar().encode(
  x="Park Name", y="Visitors"
)
```

---

# KPI Metrics

```python
st.metric("Total Visitors", f"{total:,}")
st.metric("Top Park", top_park["Park Name"])
```

---

# Giving the Dashboard a Better UX

- Create a sidebar **page switcher**
- Add new “Park Trends” page
- Line chart: visitors over time

- Optional: file upload or caching
- Optional: deploy to Streamlit Cloud
- Polish and share your dashboard!

---

# Add Navigation with Sidebar

```python
page = st.sidebar.radio("Navigate", ["Overview", "Trends"])
```

Switch logic with:

```python
if page == "Overview":
    show_overview()
elif page == "Trends":
    show_line_chart()
```

---

# Park Trend Line Chart

```python
selected_park = st.selectbox("Pick a Park", parks)
alt.Chart(df[df["Park Name"] == selected_park])...
```

- Point-enabled line chart
- Explore change across years

---

# Optional: Upload Your Own CSV

```python
uploaded_file = st.sidebar.file_uploader(...)
if uploaded_file:
    df = pd.read_csv(uploaded_file)
```

---

# Optional: Deploy to the Web

- Create a GitHub repo
- Push `app.py` and `requirements.txt`
- Deploy on [streamlit.io](https://streamlit.io)

---

# Wrap-Up

- We built an interactive, real-time dashboard with Python
- Find your own dataset, do some exploration with a Jupyter Notebook, and then use Streamlit to build a dashboard
- Find more documentation on [docs.streamlit.io](https://docs.streamlit.io)
