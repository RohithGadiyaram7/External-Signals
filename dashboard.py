import streamlit as st
import psycopg2
import pandas as pd

def get_data():
    conn = psycopg2.connect(
        dbname="telecom_db",
        user="postgres",
        password="1234",
        host="localhost",
        port="5432"
    )

    query = "SELECT * FROM events;"
    df = pd.read_sql(query, conn)
    conn.close()
    return df




st.title("📊 Telecom Complaint Dashboard")

df = get_data()

st.write("### Raw Data")
st.dataframe(df)

st.write("### Complaints by Location")
st.bar_chart(df['geo'].value_counts())

st.write("### Severity Distribution")
st.bar_chart(df['severity'].value_counts())

st.write("### Spike Events")
st.dataframe(df[df['spike'] == True])