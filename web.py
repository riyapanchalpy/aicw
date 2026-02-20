import streamlit as st
st.sidebar.title('BMI calculator app')

#BMI calculator app
st.title('BMI calculator app')
h=st.number_input('ENTER YOUR HEIGHT IN CM')
w=st.number_input('ENTER YOUR HEIGHT IN kg')
if st.button('calculator BMI'):
    bmi=w/(h/100)**2
    st.success(f'Your BMI is {bmi:.2f}')