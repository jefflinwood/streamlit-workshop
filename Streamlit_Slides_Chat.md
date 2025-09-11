---
layout: cover 
theme: default 
class: text-center
---


# Streamlit for Interactive Dashboards

### Jeff Linwood
### jlinwood@gmail.com
### Austin LangChain AI Middleware Users Group
### September 10, 2025
---

# Where We Are Going - Quick Demo

- A clean, interactive dashboard using [**Streamlit**](https://streamlit.io/)
- Filtering and exploring a **wide-format dataset**
- Metrics, bar charts, line charts using [**Altair**](https://altair-viz.github.io/)
- Sidebar-driven **navigation**
- Example of chatting with your data using [**LangChain**](https://www.langchain.com/langchain) - This approach is appropriate for small data sets - use different approaches - Model Context Protocol (MCP) or Retrieval-Augmented Generation (RAG) for larger data sets to be thrifty with the context


---
layout: image

# the image source
image: ./dashboard.png
backgroundSize: contain

---

---

# Tools We'll Use

- **Streamlit** for web UI
- **Pandas** for data wrangling (could also use Polars, Databricks, Snowflake, etc.)
- **Altair** for charts
- **Langchain** for LLM Integration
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

# Data Cleaning Overview

```mermaid
graph TD
  Raw[Raw CSV File] --> DropCols[Drop 'Average' column, Drop empty year columns]
  DropCols --> Melt[Use melt to reshape]
  Melt --> Clean[Fill NA, convert types]
  Clean --> df_long[Final DataFrame]
```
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
---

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
- Add new **Park Trends** page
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

# Intro to LangChain

- LangChain lets you work with LLMs from Python or JavaScript/TypeScript
- Includes LLM Concepts like prompts, responses, chains
- Allows us to use multiple LLM API Providers
- Using it for a basic "Chat with your CSV" feature
- Not using RAG or a vector store, we're including the live, filtered CSV data we're looking at in the dashboard in the prompt
- Do have to be aware of context size, token limits, pricing

---

# LangChain Integration

```python
llm = ChatOpenAI(temperature=1, model="gpt-5-mini")
```

---

# Data Flow for the LLM Chat

```mermaid
sequenceDiagram
  participant User
  participant Streamlit
  participant LangChain
  participant LLM

  User->>Streamlit: Enters query in chat
  Streamlit->>LangChain: Build prompt with query + filtered data frame
  LangChain->>LLM: Invoke prompt
  LLM-->>LangChain: Response
  LangChain-->>Streamlit: Return result
  Streamlit-->>User: Display chat response
```

---

# Creating a Prompt and Getting a Response

```python
    context = filtered_df.head(500).to_csv(index=False)
    prompt = PromptTemplate.from_template("""
You are a helpful assistant that answers questions about national park visitors.
Use the following data in CSV format:
{context}

Question: {query}
Answer:
""")
    chain = prompt | llm
    response = chain.invoke({"context": context, "query": query})
```


---

# Next Steps

- Use Retrieval-Augmented Generation (RAG) to selectively include data into the context
- Use Model Context Protocol (MCP) to allow the LLM to ask for specific information from an API
- Try your own data set
- Integrate this with another LLM API or a different OpenAI model
- Try your own analysis questions in the prompt
- Think about guardrails and observability for the chat messages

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

# Optional: Streamlit + LLM Ideas

Note - you do want to consider data privacy here, in particular if there is any personally identifiable information (PII) or confidential data.

- Create a hobby dataset, and then chat with it (like collectibles)
- Use RAG with customer support tickets for an internal support tool
- Chat with a collection of saved web pages (using RAG or MCP)
- Follow the [Streamlit Tutorial](https://docs.streamlit.io/get-started/tutorials/create-an-app), and then integrate an LLM yourself

---

# Wrap-Up

- We built an interactive, real-time dashboard with Python
- We also integrated an LLM Chat into the application, sending data along with the user's request over to OpenAI through their API
- Streamlit is great for prototypes - should be much faster to build than a Django or Next.js application
- Find your own dataset, do some exploration with a Jupyter Notebook, and then use Streamlit to build a dashboard
- Find more documentation on [docs.streamlit.io](https://docs.streamlit.io)
- [Chat with an LLM documentation](https://docs.streamlit.io/develop/tutorials/chat-and-llm-apps/build-conversational-apps)
- [Using OpenAI with Langchain in Python](https://python.langchain.com/docs/integrations/chat/openai/)
- Find me at [www.jefflinwood.com](https://www.jefflinwood.com/) or jlinwood@gmail.com
- Check out my open source project [ZapCircle](https://www.zapcircle.com/)
- Check out this repo on [GitHub](https://github.com/jefflinwood/streamlit-workshop)

---