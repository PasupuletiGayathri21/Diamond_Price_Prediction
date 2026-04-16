
import streamlit as st
import pandas as pd
import numpy as np
import pickle
import os

# =========================
# Load model and features
# =========================
BASE_DIR = os.path.dirname(os.path.abspath(__file__))

model = pickle.load(open(os.path.join(BASE_DIR, "random_forest_model.pkl"), "rb"))
features = pickle.load(open(os.path.join(BASE_DIR, "features.pkl"), "rb"))

st.title("💎 Diamond Price Prediction")

# Inputs
carat = st.number_input("Carat", min_value=0.0, step=0.1)
cut = st.selectbox("Cut", ["Fair", "Good", "Very Good", "Premium", "Ideal"])
color = st.selectbox("Color", ["J","I","H","G","F","E","D"])
clarity = st.selectbox("Clarity", ["I1","SI2","SI1","VS2","VS1","VVS2","VVS1","IF"])
depth = st.number_input("Depth", step=0.1)
table = st.number_input("Table", step=0.1)
x = st.number_input("Length (x)", step=0.1)
y = st.number_input("Width (y)", step=0.1)
z = st.number_input("Height (z)", step=0.1)

# Encoding
cut_map = {'Fair':0,'Good':1,'Very Good':2,'Premium':3,'Ideal':4}
color_map = {'J':0,'I':1,'H':2,'G':3,'F':4,'E':5,'D':6}
clarity_map = {'I1':0,'SI2':1,'SI1':2,'VS2':3,'VS1':4,'VVS2':5,'VVS1':6,'IF':7}

# Predict
if st.button("Predict Price 💰"):

    volume = x * y * z

    input_data = pd.DataFrame({
        "carat":[carat],
        "cut":[cut_map[cut]],
        "color":[color_map[color]],
        "clarity":[clarity_map[clarity]],
        "depth":[depth],
        "table":[table],
        "x":[x],
        "y":[y],
        "z":[z],
        "volume":[volume]
    })

    input_data = input_data.reindex(columns=features, fill_value=0)

    prediction_log = model.predict(input_data)
    prediction = np.expm1(prediction_log)

    st.success(f"💎 Price: ₹ {prediction[0]:,.2f}")