import pandas as pd
import streamlit as st
import matplotlib.pyplot as plt
st.title("Mobile Recommentation System")
st.header("EDA Page")
cleaned_df=pd.read_csv('cleaned_df.csv')
cleaned_df.drop(['review_id','customer_name','price_local'],axis=1,inplace=True)
tab1, tab2, tab3, tab4, tab5 = st.tabs([
    "🛍️ Brand Analysis",
    "📱 Model Analysis",
    "⭐ Rating Analysis",
    "🙂😐🙁 Sentiment Analysis",
    "🌐 Source Analysis"
])


with tab1:

    st.subheader("🛍️ Brand-wise Mobile Count")

    brand_count = cleaned_df["brand"].value_counts()

    fig, ax = plt.subplots(figsize=(8,5))

    ax.bar(brand_count.index, brand_count.values)

    ax.set_xlabel("Brand")
    ax.set_ylabel("Number of Mobiles")
    ax.set_title("Brand-wise Mobile Count")

    plt.xticks(rotation=90)

    st.pyplot(fig)

with tab2:

    st.subheader("Model Analysis")

    fig, ax = plt.subplots(figsize=(8,5))

    ax.hist(cleaned_df["model"], bins=20)

    ax.set_xlabel("Model")
    ax.tick_params(axis='x', labelrotation=90)

    ax.set_ylabel("Frequency")

    st.pyplot(fig)

st.dataframe(cleaned_df,hide_index=True)

with tab3:

    st.subheader("Rating Analysis")

    fig, ax = plt.subplots(figsize=(8,5))

    ax.hist(cleaned_df["rating"], bins=20)

    ax.set_xlabel("Rating")

    ax.set_ylabel("Frequency")

    st.pyplot(fig)

st.dataframe(cleaned_df,hide_index=True)

with tab4:

    st.subheader("Sentiment Analysis")

    fig, ax = plt.subplots(figsize=(8,5))

    ax.hist(cleaned_df["sentiment"], bins=20)

    ax.set_xlabel("Sentiment")

    ax.set_ylabel("Frequency")

    st.pyplot(fig)

st.dataframe(cleaned_df,hide_index=True)


with tab4:

    st.subheader("Source Analysis")

    fig, ax = plt.subplots(figsize=(8,5))

    ax.hist(cleaned_df["source"], bins=20)

    ax.set_xlabel("Source")

    ax.set_ylabel("Frequency")

    st.pyplot(fig)

st.dataframe(cleaned_df,hide_index=True)


