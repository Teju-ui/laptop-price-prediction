import streamlit as st
import numpy as np
import joblib
model=joblib.load("rf_model.pkl")
st.title("laptop Price Prediction App ")
st.divider()
st.write("with this app after using the calculation  button you entered the value of processor_speed,ram_size,storage_capacity ,you can get the price the estimation for the laptop you want.")
st.divider()
processor_speed =st.number_input("enter processor speed",value=2.50,step=0.50)
ram_size=st.number_input("enter Ram size" ,value=16,step=8)
storage_capacity=st.number_input("enter storage capacity",value=512,step=256)
x=[processor_speed,ram_size,storage_capacity]
st.divider()
prediction=st.button("Price Estimation Button!")
st.divider()
if prediction:
    st.balloons()
    x1 = np.array(x)
    prediction = model.predict([x1])[0]


    st.write(f"Price Estimation for the laptop is ₹{prediction:,.2f}")
else:
    st.write("Please use the button to get a prediction.")