# 📱 Mobile Product Segmentation Using Recommendation System

## 📌 Project Overview

The **Mobile Product Segmentation Using Recommendation System** is a Machine Learning project developed to segment mobile products and recommend similar products based on their features.

In this project, **K-Means Clustering** is used to group similar mobile products into different clusters based on their characteristics. Additionally, **Cosine Similarity** is applied to measure the similarity between mobile products and recommend products with similar features.

The project uses a dataset containing more than **50,000 records** to perform product segmentation and similarity-based recommendations.

By combining clustering and similarity techniques, the project provides an approach to identifying product groups and helping users discover similar mobile products.

## 🎯 Project Objectives

- Analyze mobile product data and understand product characteristics.
- Perform data cleaning and preprocessing.
- Identify relevant features for product segmentation.
- Apply K-Means Clustering to group similar mobile products.
- Calculate product similarity using Cosine Similarity.
- Identify and rank similar mobile products.
- Develop a recommendation approach based on product similarities.
- Help users discover mobile products with similar characteristics.

## 🛠️ Technologies Used

| Technology | Purpose |
|---|---|
| Python | Programming and model development |
| Pandas | Data cleaning and manipulation |
| NumPy | Numerical operations |
| Matplotlib | Data visualization |
| Seaborn | Exploratory data analysis |
| Scikit-learn | Machine Learning implementation |
| K-Means Clustering | Mobile product segmentation |
| Cosine Similarity | Product similarity calculation |
| Streamlit | Interactive application (if used) |
| Ollama | Local LLM integration (if used) |

## 🔄 Project Workflow

### 1. Data Collection and Understanding

Loaded and explored the mobile product dataset to understand its structure and characteristics.

**Activities Performed:**

- Imported the mobile product dataset using Pandas.
- Explored the dataset structure and dimensions.
- Examined column names and data types.
- Analyzed mobile product features.
- Worked with a dataset containing more than 50,000 records.

### 2. Data Cleaning and Preprocessing

Performed data cleaning and preprocessing to prepare the dataset for Machine Learning.

**Activities Performed:**

- Checked for missing values.
- Identified duplicate records.
- Handled missing and inconsistent data.
- Selected relevant features for product segmentation.
- Converted features into suitable numerical representations.
- Applied feature scaling where required.
- Prepared the processed dataset for model development.

### 3. Exploratory Data Analysis (EDA)

Performed Exploratory Data Analysis to understand mobile product characteristics and identify patterns in the dataset.

**Activities Performed:**

- Analyzed numerical and categorical features.
- Studied feature distributions.
- Identified relationships between product features.
- Used visualizations to understand product characteristics.
- Explored patterns and similarities within the dataset.

### 4. Machine Learning – K-Means Clustering

Implemented the **K-Means Clustering algorithm**, an unsupervised Machine Learning algorithm, to segment mobile products into different groups.

**Model Development Steps:**

1. Selected relevant product features.
2. Prepared and scaled the data.
3. Determined a suitable number of clusters.
4. Initialized the K-Means clustering model.
5. Trained the model using the processed dataset.
6. Assigned cluster labels to mobile products.
7. Analyzed the resulting product segments.

**Model Output:**

- Grouped similar mobile products into different clusters.
- Identified product segments based on selected features.
- Assigned cluster labels to each product.
- Helped identify groups of similar mobile products.

### 5. Product Recommendation – Cosine Similarity

Implemented **Cosine Similarity** to identify and recommend mobile products similar to a selected product.

Cosine Similarity is a mathematical technique used to measure the similarity between two numerical vectors by calculating the cosine of the angle between them.

A higher cosine similarity score indicates greater similarity between two product feature vectors.

**Recommendation Process:**

1. Selected relevant mobile product features.
2. Converted product features into numerical vectors.
3. Calculated cosine similarity between product vectors.
4. Compared similarity scores between products.
5. Identified products with higher similarity scores.
6. Ranked similar products based on their similarity scores.
7. Recommended similar mobile products to users.

**Recommendation Output:**

- Identifies products similar to the selected mobile product.
- Calculates similarity scores between products.
- Ranks products based on similarity.
- Displays recommended products based on feature similarities.

### 6. Combined Recommendation System Workflow

The project combines K-Means Clustering and Cosine Similarity to support mobile product segmentation and recommendations.

**Workflow:**

        Mobile Product Dataset
                  |
                  v
             Data Cleaning
                  |
                  v
          Data Preprocessing
                  |
                  v
             Feature Selection
                  |
                  v
          K-Means Clustering
                  |
                  v
          Product Segmentation
                  |
                  v
           Cosine Similarity
                  |
                  v
          Similarity Calculation
                  |
                  v
          Similar Product Ranking
                  |
                  v
           Product Recommendation

## ⭐ Key Project Highlights

- Worked with a dataset containing more than 50,000 records.
- Performed data cleaning and preprocessing.
- Conducted Exploratory Data Analysis.
- Implemented K-Means Clustering for mobile product segmentation.
- Applied Cosine Similarity to measure product similarities.
- Identified similar mobile products based on feature similarities.
- Ranked products using similarity scores.
- Combined clustering and similarity techniques for product recommendations.
- Applied unsupervised Machine Learning concepts to a real-world product recommendation use case.

## 📚 Skills Demonstrated

- Python Programming
- Data Cleaning and Preprocessing
- Exploratory Data Analysis (EDA)
- Pandas and NumPy
- Data Visualization
- Unsupervised Machine Learning
- K-Means Clustering
- Cosine Similarity
- Feature Selection
- Feature Scaling
- Product Segmentation
- Recommendation Systems
- Similarity-Based Recommendations
- Model Development

## 📝 Conclusion

The **Mobile Product Segmentation Using Recommendation System** project demonstrates the application of Machine Learning techniques to group similar mobile products and recommend products based on their characteristics.

K-Means Clustering is used to identify different product segments, while Cosine Similarity measures the similarity between products and helps identify relevant recommendations.

By combining these techniques, the project provides an approach to product segmentation and similarity-based recommendations.

This project helped strengthen practical knowledge of Python, data preprocessing, unsupervised Machine Learning, clustering algorithms, similarity calculations, and recommendation systems.


## 📌 Project Information

**Project Name:** Mobile Product Segmentation Using Recommendation System

**Dataset Size:** 50,000+ Records

**Machine Learning Algorithm:** K-Means Clustering

**Recommendation Technique:** Cosine Similarity

**Learning Type:** Unsupervised Machine Learning

**Programming Language:** Python

**Libraries:** Pandas | NumPy | Scikit-learn | Matplotlib | Seaborn

