import streamlit as st
import pickle
import numpy as np
import pandas as pd

# Load files
pipe = pickle.load(open('pipe.pkl', 'rb'))
df = pickle.load(open('df.pkl', 'rb'))

st.title("💻 Laptop Price Predictor")

# User inputs
Company = st.selectbox('Brand', df['Company'].unique())
TypeName = st.selectbox('Type', df['TypeName'].unique())
Ram = st.selectbox('RAM (in GB)', [2, 4, 6, 8, 12, 16, 24, 32, 64])
Weight = st.number_input("Laptop Weight (in kg)", min_value=0.5, step=0.1)

TouchScreen = st.selectbox('Touchscreen', ['Yes', 'No'])
IPS = st.selectbox('IPS Display', ['Yes', 'No'])

Screen_size = st.number_input("Screen Size (in inches)", min_value=1.0, step=0.1)

resolution = st.selectbox(
    'Screen Resolution',
    ['1920x1080', '1366x768', '1600x900', '3840x2160',
     '3200x1800', '2880x1800', '2560x1600',
     '2560x1440', '2304x1440']
)

CPU = st.selectbox('CPU Brand', df['Cpu brand'].unique())
HDD = st.selectbox('HDD (in GB)', [0, 128, 256, 512, 1024])
SSD = st.selectbox('SSD (in GB)', [0, 128, 256, 512, 1024])
GPU = st.selectbox('GPU Brand', df['Gpu brand'].unique())
OS = st.selectbox('Operating System', df['OS'].unique())

# Convert categorical Yes/No to 0/1
TouchScreen = 1 if TouchScreen == 'Yes' else 0
IPS = 1 if IPS == 'Yes' else 0

# PPI calculation
X_res = int(resolution.split('x')[0])
Y_res = int(resolution.split('x')[1])
PPI = ((X_res ** 2 + Y_res ** 2) ** 0.5) / Screen_size

# Prediction
if st.button('Predict Price'):
    query = pd.DataFrame({
        'Company': [Company],
        'TypeName': [TypeName],
        'Ram': [Ram],
        'Weight': [Weight],
        'Touchscreen': [TouchScreen],
        'Ips': [IPS],
        'PPI': [PPI],
        'Cpu brand': [CPU],
        'HDD': [HDD],
        'SSD': [SSD],
        'Gpu brand': [GPU],
        'OS': [OS]
    })

    predicted_price = int(np.exp(pipe.predict(query)[0]))
    st.success(f"💰 The predicted price is ₹ {predicted_price}")
