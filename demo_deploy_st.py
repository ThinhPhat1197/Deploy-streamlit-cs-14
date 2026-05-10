import streamlit as st 
import pandas as pd

st.title('Deploy Streamlit App', text_alignment= 'center')
df = pd.DataFrame([{'Ten': 'Phat', 'Tuoi': 18, 'Nghe': 'BI'}])
st.dataframe(df)
if st.button('Balloons'):
    st.balloons()
