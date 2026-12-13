import streamlit as st
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

st.set_page_config(page_title="Food Delivery Analysis", layout="wide")
st.title("Food Delivery Data Analysis")

# ---------- Load data ----------
uploaded = st.sidebar.file_uploader("food_delivery.csv upload karein", type="csv")

if uploaded is None:
    st.info("Left sidebar se food_delivery.csv upload karein.")
    st.stop()

data = pd.read_csv(uploaded)
df = pd.DataFrame(data)

# ---------- Raw data ----------
st.header("1. Data Overview")
st.subheader("Head")
st.dataframe(df.head())
st.subheader("Tail")
st.dataframe(df.tail())

col1, col2 = st.columns(2)
with col1:
    st.subheader("Describe")
    st.dataframe(df.describe())
with col2:
    st.subheader("Shape")
    st.write(df.shape)
    st.subheader("Duplicates (before)")
    st.write(int(df.duplicated().sum()))

# ---------- Cleaning ----------
st.header("2. Data Cleaning")

df['City'] = df['City'].str.strip().str.title()
df['Time_Slot'] = df['Time_Slot'].str.strip().str.title()
df['Status'] = df['Status'].str.strip().str.title()

st.subheader("Null values (before)")
st.write(df.isnull().sum())

df['Delivery_Min'] = df['Delivery_Min'].fillna(df['Delivery_Min'].mean())
df['Order_Amount'] = df['Order_Amount'].fillna(df['Order_Amount'].mean())

st.subheader("Null values (after)")
st.write(df.isnull().sum())

df.drop_duplicates(inplace=True)
st.subheader("Duplicates (after)")
st.write(int(df.duplicated().sum()))

st.subheader("Cleaned Data")
st.dataframe(df)

# ---------- Charts ----------
st.header("3. Charts")

# Chart 1: Scatter
st.subheader("Delivery_Min vs Order_Amount")
fig1, ax1 = plt.subplots(figsize=(10, 5))
ax1.scatter(data.index, data['Delivery_Min'], color='teal', alpha=0.5)
ax1.set_xlabel('Order_Amount')
ax1.set_ylabel('Delivery_Min')
ax1.set_title('Delivery_Min vs Order_Amount')
ax1.grid(True, linestyle='--', alpha=0.5)
st.pyplot(fig1)

# Chart 2: Bar plot
st.subheader("Order Amount by City")
fig2, ax2 = plt.subplots()
sns.barplot(
    data=df,
    x='City',
    y='Order_Amount',
    palette='viridis',
    errorbar=None,
    ax=ax2
)
ax2.set_title('Order Amount by City')
ax2.set_xlabel('City')
ax2.set_ylabel('Order Amount')
st.pyplot(fig2)

# Chart 3: Count plot
st.subheader("Order Status by Time Slot")
fig3, ax3 = plt.subplots(figsize=(8, 4))
sns.countplot(data=df, x='Time_Slot', hue='Status', palette='Set2', ax=ax3)
ax3.set_title('Order Status by Time Slot')
ax3.set_xlabel('Time Slot')
ax3.set_ylabel('Count')
ax3.legend(title='Status')
st.pyplot(fig3)
