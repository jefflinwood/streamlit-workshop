import streamlit as st
import pandas as pd
import altair as alt

from langchain_openai import ChatOpenAI
from langchain.prompts import PromptTemplate

# --- Page Setup ---
st.set_page_config(page_title="National Park Visitors", layout="wide")

# --- Sidebar Navigation ---
page = st.sidebar.radio("Navigate", ["Dashboard Overview", "Park Trends Over Time"])

# --- Load and Prepare Data ---
df = pd.read_csv("national_park_visits.csv", thousands=',')

# Drop unnecessary columns
df = df.drop(columns=['Average'], errors='ignore')
df = df.dropna(axis='columns', how='all')

# Reshape from wide to long
df_long = df.melt(id_vars=["Park Name"], 
                  var_name="Year", 
                  value_name="Visitors")

# Clean data
df_long["Visitors"] = df_long["Visitors"].fillna(0).astype(int)
df_long["Year"] = df_long["Year"].astype(int)

years = sorted(df_long["Year"].unique())
parks = sorted(df_long["Park Name"].unique())

# === PAGE: Dashboard Overview ===
if page == "Dashboard Overview":
    st.title("National Park Visitors Dashboard")
    st.write("Explore park visitation data by year")

    selected_year = st.sidebar.selectbox("Select Year", years)
    selected_parks = st.sidebar.multiselect("Select Park(s)", parks, default=parks)

    filtered_df = df_long[
        (df_long["Year"] == selected_year) &
        (df_long["Park Name"].isin(selected_parks))
    ]

    st.subheader(f"Visitor Counts in {selected_year}")
    tab1, tab2 = st.tabs(["📊 Chart", "📄 Table"])

    bar_chart = alt.Chart(filtered_df).mark_bar().encode(
        x=alt.X("Park Name", sort="-y"),
        y="Visitors",
        tooltip=["Park Name", "Visitors"]
    ).properties(width=700)

    with tab1:
        st.altair_chart(bar_chart)

    with tab2:
        st.dataframe(filtered_df)

    # KPIs
    st.subheader("Key Metrics")
    total_visitors = filtered_df["Visitors"].sum()
    top_park = filtered_df.loc[filtered_df["Visitors"].idxmax()]

    col1, col2 = st.columns(2)
    col1.metric(f"Total Visitors in {selected_year}", f"{total_visitors:,}")
    col2.metric(f"Most Visited Park", top_park["Park Name"])

# === PAGE: Park Trends Over Time ===
elif page == "Park Trends Over Time":
    st.title("Park Visitation Trends")
    st.write("View historical trends for individual parks")

    selected_single_park = st.selectbox("Select a Park", parks)
    trend_df = df_long[df_long["Park Name"] == selected_single_park]

    line_chart = alt.Chart(trend_df).mark_line(point=True).encode(
        x=alt.X("Year:O", title="Year"),
        y=alt.Y("Visitors", title="Visitor Count"),
        tooltip=["Year", "Visitors"]
    ).properties(
        title=f"{selected_single_park} Visitor Trend",
        width=800
    )

    st.altair_chart(line_chart)
    st.dataframe(trend_df)

# Chat with the Data

llm = ChatOpenAI(temperature=1, model="gpt-5-mini")

st.title("Chat With Your Data")

# Initialize chat history
if "messages" not in st.session_state:
    st.session_state.messages = []


# Display chat messages from history on app rerun
for message in st.session_state.messages:
    with st.chat_message(message["role"]):
        st.markdown(message["content"])

query = st.chat_input("Ask a question about park visitors")

if query:
    with st.chat_message("user"):
        st.markdown(query)
    st.session_state.messages.append({"role": "user", "content": query})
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
    with st.chat_message("assistant"):
        st.markdown(response.content)
    st.session_state.messages.append({"role": "assistant", "content": response.content})
