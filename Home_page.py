import streamlit as st
import pandas as pd

from sklearn.compose import ColumnTransformer
from sklearn.preprocessing import OrdinalEncoder
from sklearn.preprocessing import MinMaxScaler

cleaned_df=pd.read_csv('cleaned_df.csv')

st.set_page_config(
    page_title="Mobile Recommendation System",
    page_icon="📱",
    layout="wide"
)

st.title("📱 Mobile Recommendation System")

st.image(
    "images/mobile.jpg",
    caption="",
    use_container_width=True
)

st.markdown("""
<div style="
    background-color:#E8F5E9;
    padding:20px;
    border-radius:10px;
    border-left:6px solid #4CAF50;
">
<h2>👋 Welcome to the Mobile Recommendation System</h2>

<p>
Discover the best smartphone tailored to your needs.
Compare brands, explore features, and get smart recommendations based on your preferences.
</p>

<p><b>📱 Let's find your perfect mobile!</b></p>

</div>
""", unsafe_allow_html=True)


# -----------------------------
# Categorical Columns
# -----------------------------

ordi_col = [
    "sentiment",
    "verified_purchase",
    "brand",
    "model",
    "currency",
    "country",
    "language",
    "source"
]


# -----------------------------
# Numerical Columns
# -----------------------------

num_col = [
    "price_usd",
    "exchange_rate_to_usd",
    "age",
    "rating",
    "battery_life_rating",
    "camera_rating",
    "performance_rating",
    "design_rating",
    "display_rating",
    "helpful_votes"
]


# -----------------------------
# Preprocessing Pipeline
# -----------------------------

ct = ColumnTransformer(

    transformers=[

        (
            "ordinal",
            OrdinalEncoder(
                handle_unknown="use_encoded_value",
                unknown_value=-1
            ),
            ordi_col
        ),

        (
            "scale",
            MinMaxScaler(),
            num_col
        )

    ],

    remainder="drop"

)


# -----------------------------
# Fit & Transform
# -----------------------------

encoded_df = ct.fit_transform(cleaned_df)

import pandas as pd
from sklearn.metrics.pairwise import cosine_similarity

def recommend_phone(brand, price, rating):

    # Filter selected brand
    brand_df = cleaned_df[cleaned_df["brand"] == brand]

    if brand_df.empty:
        return pd.DataFrame()

    # -----------------------------
    # Create User Input
    # -----------------------------

    user_input = pd.DataFrame({

        "sentiment":[brand_df["sentiment"].mode()[0]],

        "verified_purchase":[brand_df["verified_purchase"].mode()[0]],

        "brand":[brand],

        "model":[brand_df["model"].mode()[0]],

        "currency":[brand_df["currency"].mode()[0]],

        "country":[brand_df["country"].mode()[0]],

        "language":[brand_df["language"].mode()[0]],

        "source":[brand_df["source"].mode()[0]],

        "price_usd":[price],

        "exchange_rate_to_usd":[brand_df["exchange_rate_to_usd"].mean()],

        "age":[brand_df["age"].mean()],

        "rating":[rating],

        "battery_life_rating":[brand_df["battery_life_rating"].mean()],

        "camera_rating":[brand_df["camera_rating"].mean()],

        "performance_rating":[brand_df["performance_rating"].mean()],

        "design_rating":[brand_df["design_rating"].mean()],

        "display_rating":[brand_df["display_rating"].mean()],

        "helpful_votes":[brand_df["helpful_votes"].mean()]

    })

    # -----------------------------
    # Encode User Input
    # -----------------------------

    user_encoded = ct.transform(user_input)

    # -----------------------------
    # Cosine Similarity
    # -----------------------------

    similarity = cosine_similarity(
        user_encoded,
        encoded_df
    )

    similarity_scores = list(enumerate(similarity[0]))

    similarity_scores = sorted(
        similarity_scores,
        key=lambda x: x[1],
        reverse=True
    )

    # -----------------------------
    # Store Recommendations
    # -----------------------------

    recommendations = []

    added_models = set()

    for index, score in similarity_scores:

        model = cleaned_df.iloc[index]["model"]

        if model not in added_models:

            added_models.add(model)

            recommendations.append({

                "Model": model,

                "Brand": cleaned_df.iloc[index]["brand"],

                "Price": cleaned_df.iloc[index]["price_usd"],

                "Rating": cleaned_df.iloc[index]["rating"]

                

            })

        if len(recommendations) == 5:
            break

    return pd.DataFrame(recommendations)




brand = st.selectbox(
    "Select Your Favorite Brand",
    sorted(cleaned_df["brand"].unique())
)

price = st.number_input(
    "Price",
    min_value=0.0
)

rating = st.slider(
    "Rating",
    1.0,
    5.0,
    4.0
)

if st.button("Search"):

    result = recommend_phone(
        brand,
        price,
        rating
    )

    st.subheader("Your Top 5 Recommended Phones")
    st.balloons()

    st.dataframe(result)