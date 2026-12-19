import streamlit as st
import pickle
import pandas as pd
import os

# Importing module for preparing the dataframe
from model_final import prepare_dataframe

def load_model():
    model_path = os.path.join('..', 'Model', 'model_3.pkl')  # Sử dụng '..' để quay lại thư mục cha
    with open(model_path, 'rb') as file:
        data = pickle.load(file)
    return data

# Load model and related components
data = load_model()
model = data["MODEL"]
label_encoders = data["LABEL_ENCODERS"]
scaler = data["SCALER"]

def show_predict_page():
    st.title("Software Developer Salary Prediction")
    st.write("### We need some information to predict the salary")

    # User inputs
    age_options = [
        "18-24 years old",
        "25-34 years old",
        "35-44 years old",
        "45-54 years old",
        "55-64 years old",
        "65 years or older",
        "Prefer not to say"
    ]

    dev_type_options = [
        'Senior Executive (C-Suite, VP, etc.)', 
        'Developer, back-end', 
        'Developer, front-end', 
        'Developer, full-stack', 
        'System administrator', 
        'Developer, QA or test', 
        'Designer', 
        'Data scientist or machine learning specialist', 
        'Data or business analyst', 
        'Security professional', 
        'Research & Development role', 
        'Developer, mobile', 
        'Database administrator', 
        'Developer, embedded applications or devices', 
        'Developer, desktop or enterprise applications', 
        'Engineer, data', 
        'Product manager', 
        'Academic researcher', 
        'Cloud infrastructure engineer', 
        'Other (please specify):', 
        'Developer Experience', 
        'Engineering manager', 
        'DevOps specialist', 
        'Engineer, site reliability', 
        'Project manager', 
        'Blockchain', 
        'Developer, game or graphics', 
        'Developer Advocate', 
        'Hardware Engineer', 
        'Educator', 
        'Scientist', 
        'Marketing or sales professional', 
        'Student'
    ]

    orgsize_options = [
        '2 to 9 employees', 
        '10 to 19 employees', 
        '20 to 99 employees', 
        '100 to 499 employees', 
        '500 to 999 employees', 
        '1,000 to 4,999 employees', 
        '5,000 to 9,999 employees', 
        '10,000 or more employees', 
        'Just me - I am a freelancer, sole proprietor, etc.', 
        'I don’t know'
    ]

    aiselect_options = [
        'Yes', 
        "No, and I don't plan to", 
        'No, but I plan to soon'
    ]

    remotework_options = [
        'Remote', 
        'Hybrid (some remote, some in-person)', 
        'In-person', 
        "Other"
    ]

    currency_options = [
        'USD - United States dollar', 
        'INR - Indian rupee'
    ]

    education_level_options = [
        'Bachelor’s degree (B.A., B.S., B.Eng., etc.)', 
        'Some college/university study without earning a degree', 
        'Master’s degree (M.A., M.S., M.Eng., MBA, etc.)', 
        'Primary/elementary school', 
        'Professional degree (JD, MD, Ph.D, Ed.D, etc.)', 
        'Associate degree (A.A., A.S., etc.)', 
        'Secondary school (e.g. American high school, German Realschule or Gymnasium, etc.)', 
        'Something else'
    ]
    
    # User input fields with unique keys
    education_input = st.selectbox("Education Level", education_level_options, key='education_unique')
    age_input = st.selectbox("Age", age_options, key='age_unique')
    dev_type_input = st.selectbox("Developer Type", dev_type_options, key='dev_type_unique')
    orgsize_input = st.selectbox("Organisation Size", orgsize_options, key='orgsize_unique')
    aiselect_input = st.selectbox("Do you currently use AI tools in your development process?", aiselect_options, key='ai_select_unique')
    currency_input = st.selectbox("Which currency do you use day-to-day?", currency_options, key='currency_unique')
    experience_input = st.slider("Years of Experience", 0, 50, 3, key='experience_unique')
    yearscode_input = st.slider("Years of Coding Experience", 0, 50, 3, key='years_code_unique')
    yearscodepro_input = st.slider("Years of Professional Coding Experience", 0, 50, 3, key='years_code_pro_unique')
    remotework_input = st.selectbox("Current Work Situation Description", remotework_options, key='remote_work_unique')
    databases_input = st.text_input("Databases you have worked with (separated by ;)", key='databases_unique')
    languages_input = st.text_input("Programming Languages you have worked with (separated by ;)", key='languages_unique')
    learning_sources_input = st.text_input("Learning Sources you have used (separated by ;)", key='learning_sources_unique')

    ok = st.button("Calculate Salary", key='calculate_unique')
    if ok:
        # Prepare input data for prediction
        input_data = {
            'Age': [age_input],
            'AISelect': [aiselect_input],
            'OrgSize': [orgsize_input],
            'DevType': [dev_type_input],
            'YearsCode': [yearscode_input],
            'WorkExp': [experience_input],
            'YearsCodePro': [yearscodepro_input],
            "RemoteWork": [remotework_input],
            'Currency': [currency_input],
            "EdLevel": [education_input],
            "LanguageHaveWorkedWith": [databases_input],
            "DatabaseHaveWorkedWith": [languages_input],
            "LearnCode": [learning_sources_input]
        }
        
        # Create DataFrame for prediction
        df = pd.DataFrame(input_data)
        salary = prepare_dataframe(df, model, label_encoders, scaler)
        st.subheader(f"The estimated annual salary is ${salary[0]:,.2f}")

# show_predict_page()