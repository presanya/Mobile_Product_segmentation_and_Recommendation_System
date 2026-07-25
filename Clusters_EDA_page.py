import pandas as pd
import streamlit as st
import matplotlib.pyplot as plt
st.title("Mobile Recommentation System")
st.header("Clusterwise EDA Page")
cleaned_cluster_df=pd.read_csv('cleaned_cluster_df.csv',index_col=False)

tab1, tab2, tab3, tab4, tab5 = st.tabs([
    "🛍️ Brand Analysis",
    "📱 Model Analysis",
    "⭐ Rating Analysis",
    "💰 Price Analysis",
    "🧩 Clusters Analysis"
])

with tab1:

    st.subheader("🛍️  Cluster Based Brand-wise Mobile Count")

    brand_count = cleaned_cluster_df["brand"].value_counts()

    fig, ax = plt.subplots(figsize=(8,5))

    ax.bar(brand_count.index, brand_count.values)

    ax.set_xlabel("Brand")
    ax.set_ylabel("Number of Mobiles")
    ax.set_title("Brand-wise Mobile Count")

    plt.xticks(rotation=45)

    st.pyplot(fig)

with tab2:

    st.subheader("Model Analysis")

    fig, ax = plt.subplots(figsize=(15,6))

    ax.hist(cleaned_cluster_df["model"], bins=50)

    ax.set_xlabel("Model")
    ax.tick_params(axis='x', labelrotation=90)

    ax.set_ylabel("Frequency")

    st.pyplot(fig)  

with tab3:

    st.subheader("⭐ Top 10 Highest Rated Models")

    model_rating = (
        cleaned_cluster_df.groupby("model")["rating"]
        .mean()
        .sort_values(ascending=False)
        .head(10)
    )

    fig, ax = plt.subplots(figsize=(10,5))

    ax.bar(model_rating.index, model_rating.values)

    ax.set_xlabel("Mobile Model")
    ax.set_ylabel("Average Rating")
    ax.set_title("Top 10 Highest Rated Mobile Models")

    plt.xticks(rotation=90)

    st.pyplot(fig)



with tab4:

        st.subheader("Modelwise Price Analysis")

        brand_count = cleaned_cluster_df.groupby('model')["price_usd"].max()
    
        fig, ax = plt.subplots(figsize=(8,5))
    
        ax.bar(brand_count.index, brand_count.values)
    
        ax.set_xlabel("Brand")
        ax.set_ylabel("Maximum of model price")
        ax.set_title("Model-wise Max price")
    
        plt.xticks(rotation=90)
    
        st.pyplot(fig)

with tab5:

    st.subheader("🧩 Clusterwise Analysis")
    summary = cleaned_cluster_df.groupby("cluster_no").agg(
    Total_Mobiles=("model", "count"),
    Avg_Price=("price_usd", "mean"),
    Avg_Rating=("rating", "mean"))
    st.dataframe(summary)



st.subheader("Cleaned Cluster Dataframe")      


st.dataframe(cleaned_cluster_df)    