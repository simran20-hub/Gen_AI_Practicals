import streamlit as st
import pandas as pd
from data_extractor import extract

## title
st.title("Financial Data Extractor")

## text box
paragraph=st.text_area("Enter Financial Paragraph")


## Extract botton
if st.button("Extract"):
    if paragraph:
        extracted_data=extract(paragraph)
        # data={
        #     'Measure':['Revenue', 'EPS'],
        #     'Estimated': [extracted_data['revenue_expected'], extracted_data['eps_expected']],
        #     'Actual': [extracted_data['revenue_actual'], extracted_data['eps_actual'] ]
        # }

        data={
            'Measure':['Company', 'Revenue', 'EPS'],
            'Estimated':[
                extracted_data['company_name'], extracted_data['revenue_expected'], extracted_data['eps_expected']
            ],

            'Actual': [
                extracted_data['company_name'], extracted_data['revenue_actual'], extracted_data['eps_actual'] 
                ]
        }
        df=pd.DataFrame(data)
        st.table(df)

    else:
        st.warning("Please enter a financial paragraph to extract data.")
