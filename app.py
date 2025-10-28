import streamlit as st
import pandas as pd
from utils.llm_module import interpret_symptoms
from utils.code_mapping import map_to_codes

st.title("🏥 Healthcare Visit Assistant MVP")

user_input = st.text_area("Describe your symptoms:", "I have chest pain and shortness of breath")

if st.button("Analyze"):
    interpreted = interpret_symptoms(user_input)
    if not interpreted:
        st.warning("No known symptoms detected. Please try again.")
    else:
        results = map_to_codes(interpreted, 'icd_cpt_data.csv')
        st.subheader("🔍 Suggested Diagnoses and Procedures")
        st.dataframe(pd.DataFrame(results)[[
            "Symptom", "Confidence", "ICD10_Code", "ICD10_Desc", 
            "CPT_Code", "CPT_Desc", "DRG_Code", "DRG_Desc", 
            "Insurance_Type", "Estimated_Cost"
        ]])
