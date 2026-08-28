#import needed libraries
import pandas as pd
import streamlit as st
import calendar

#set the page configuration
st.set_page_config(page_title = "Sales Dashboard", page_icon="🙃")

#set the title of the dashboard
st.title("Sales Dashboard")

#define what the dashboard is all about
st.markdown("This dashboard allows a user to analyze the sales activities")

#load the dataset
data = pd.read_csv("sample_data2.csv")
st.write(data) 

#Sort the month name chronologically
month_order = list(calendar.month_abbr)[1:7]

#update the main month_name in the data frame
data['Month_name'] = pd.Categorical(data['Month_name'], categories=month_order, ordered=True)
data = data.sort_values('Month_name')
st.title('Monthly Data Overview')
st.dataframe(data)

#sidebar filter
#Have option to selesct any region or all
region_options = ['All'] + list(data['Region'].unique())
region = st.sidebar.selectbox('Select Region', region_options)

#Have option to seclect any month or all
month_options = ['All'] + month_order 
month = st.sidebar.selectbox('Select Month', month_options)

#filter the data
data_filtered = data.copy()

#determine how to access data from each region or month
if region != 'All':
    data_filtered = data_filtered[data_filtered['Region'] == region]
if month != 'All':
    data_filtered = data_filtered[data_filtered['Month_name'] == month]

#KPI - Total Sales
total_sales = data_filtered['Sales'].sum()
st.metric (label = f"Total Sales", value=f"${total_sales:,.2f}")

#Charts
#chart 1 - Sales by product category
st.write('### Sales by Product Category')
chart1 = data_filtered.groupby('Product_category')['Sales'].sum()
st.bar_chart(chart1)

#chart 2 - Monthly Sales
st.write('### Sales Trend by Month')
chart2 = data_filtered.groupby('Month_name')['Sales'].sum()
st.line_chart(chart2) #Use a line chart