import numpy as np
import streamlit as st
import pickle
import pandas as pd

pipeline=pickle.load(open('pipeline.pkl','rb'))
df=pickle.load(open('df.pkl','rb'))


st.set_page_config("Delievery Time Prediction")
st.title("Delievery Time Predictor")
distance=st.number_input("Enter the Distance",value=10)
weather=st.selectbox("Enter The Whether",df['Weather'].unique())
traffic_level=st.selectbox("Enter The Traffic level",df['Traffic_Level'].unique())
time_of_day=st.selectbox("Enter The Time of Day",df['Time_of_Day'].unique())
vehicle_type=st.selectbox("Enter The Vehichle type",df['Vehicle_Type'].unique())
preparation_time=st.number_input("Enter the Preparation Type",value=16)
courier_expierence=st.number_input('Expierence year',value=4)

if st.button('Predict'):
    user_input=pd.DataFrame([{
        'Distance_km':distance,
        'Weather':weather,
        'Traffic_Level':traffic_level,
        'Time_of_Day':time_of_day,
        'Vehicle_Type':vehicle_type,
        'Preparation_Time_min':preparation_time,
        'Courier_Experience_yrs':courier_expierence
    }])

    result=pipeline.predict(user_input)[0]
    st.success(f"Predicted Delievery Time: {result:.2f} minutes")
    













