import numpy as np
import pandas as pd
import streamlit as st
from sklearn.model_selection import train_test_split
from sklearn.ensemble import RandomForestClassifier, RandomForestRegressor
from sklearn.metrics import accuracy_score

st.title("🍷 Wine Quality Prediction")
st.subheader("ML Project using RandomForest Algorithm")
st.markdown("### Created by Akash Babu")

df = pd.read_csv("WineQT.csv")

st.subheader("📄 Dataset Preview")
st.dataframe(df.head())

st.subheader("🧹 Missing Values")
st.write(df.isnull().sum())

df["binary_quality"] = df["quality"].apply(lambda q: 1 if q == 7 else 0)

if 'id' in df.columns or 'Id' in df.columns:
    df.drop(columns=[col for col in ['id', 'Id'] if col in df.columns], inplace=True)

X = df.drop(["quality", "binary_quality"], axis=1)
y_class = df["binary_quality"]
y_reg = df["quality"]

X_train, X_test, y_class_train, y_class_test, y_reg_train, y_reg_test = train_test_split(
    X, y_class, y_reg, test_size=0.2, random_state=42
)

clf_model = RandomForestClassifier() 
clf_model.fit(X_train, y_class_train)

reg_model = RandomForestRegressor() 
reg_model.fit(X_train, y_reg_train)

accuracy = accuracy_score(y_class_test, clf_model.predict(X_test))
st.write(f"✅ **Model Accuracy (Classification):** `{accuracy:.2f}`")

st.sidebar.header("🔧 Enter Wine Properties")

user_input = {}
for feature in X.columns:
    user_input[feature] = st.sidebar.number_input(
        label=f"{feature}",
        value=float(round(df[feature].mean(), 3)),
        format="%.3f"
    )

input_df = pd.DataFrame([user_input])

st.subheader("🔎 Input Summary")
st.dataframe(input_df)

if st.sidebar.button("🔍 Predict"):
    class_pred = clf_model.predict(input_df)[0]
    reg_pred = reg_model.predict(input_df)[0]
    class_result = "🍷 High Quality (7)" if class_pred == 1 else "⚠️ Not High Quality"

    st.subheader("🎯 Prediction Results")
    st.write(f"**Binary Classification:** {class_result}")
    st.write(f"**Predicted Quality Score (Regression):** `{reg_pred:.2f}`")
