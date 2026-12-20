import streamlit as st
import pandas as pd
import matplotlib.pyplot as plt


df = pd.read_csv(
    "customer_dashboard_data.csv"
)


st.title("Airline Loyalty Intelligence Dashboard")

#KPI section
col1,col2,col3 = st.columns(3)


with col1:
    st.metric(
        "Total Customers",
        len(df)
    )


with col2:
    st.metric(
        "Churn Customers",
        int(df["churn"].sum())
    )


with col3:
    st.metric(
        "Churn Rate",
        f"{df['churn'].mean()*100:.2f}%"
    )
#Charts

churn_count = df["churn"].value_counts()


fig, ax = plt.subplots()

ax.bar(
    ["Active","Churn"],
    churn_count.values
)

st.pyplot(fig)

#Segmentation
#Segmentation

st.subheader(
    "High Value At-Risk Customers"
)


priority = df[
    (df["Value Segment"]=="High Value") &
    (df["Engagement Segment"]=="Low Engagement")
]


st.dataframe(
    priority[
        [
        "Loyalty Number",
        "CLV",
        "Engagement Score",
        "Retention Action"
        ]
    ]
)



