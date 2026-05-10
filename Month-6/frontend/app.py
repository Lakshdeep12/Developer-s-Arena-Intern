import streamlit as st
import pandas as pd
import requests
import plotly.express as px
import plotly.graph_objects as go

st.set_page_config(page_title="Real Estate BI Dashboard", layout="wide")

# Custom CSS
st.markdown("""
    <style>
    .main {
        background-color: #f5f7f9;
    }
    .stButton>button {
        width: 100%;
        background-color: #2e7d32;
        color: white;
    }
    </style>
    """, unsafe_allow_html=True)

st.title("🏢 Real Estate Market Analytics & Prediction")

# Sidebar for Inputs
st.sidebar.header("Property Details")
area = st.sidebar.slider("Area (sqft)", 500, 5000, 1500)
bedrooms = st.sidebar.selectbox("Bedrooms", [1, 2, 3, 4, 5])
bathrooms = st.sidebar.selectbox("Bathrooms", [1, 2, 3])
age = st.sidebar.slider("Property Age (Years)", 0, 50, 5)
location = st.sidebar.selectbox("Location", ["City Center", "Suburb", "Rural"])
prop_type = st.sidebar.selectbox("Property Type", ["Apartment", "House", "Villa"])

# Main Dashboard
col1, col2 = st.columns([1, 1])

with col1:
    st.subheader("Price Prediction")
    if st.button("Calculate Market Value"):
        payload = {
            "area": area,
            "bedrooms": bedrooms,
            "bathrooms": bathrooms,
            "age": age,
            "location": location,
            "property_type": prop_type
        }
        
        try:
            response = requests.post("http://localhost:8000/api/v1/predict", json=payload)
            data = response.json()
            
            if data['status'] == 'success':
                price = data['predicted_price']
                st.success(f"### Estimated Price: ₹{price:,.2f}")
                
                # Gauge Chart
                fig = go.Figure(go.Indicator(
                    mode = "gauge+number",
                    value = price,
                    domain = {'x': [0, 1], 'y': [0, 1]},
                    title = {'text': "Market Valuation (INR)"},
                    gauge = {'axis': {'range': [None, 60000000]},
                            'bar': {'color': "darkgreen"},
                            'steps' : [
                                {'range': [0, 20000000], 'color': "lightgray"},
                                {'range': [20000000, 40000000], 'color': "gray"}]}))
                st.plotly_chart(fig, use_container_width=True)
        except Exception as e:
            st.error("Could not connect to Prediction API. Make sure the backend is running.")

with col2:
    st.subheader("Market Trends (Mock Data)")
    # Sample trend data
    trend_data = pd.DataFrame({
        'Month': ['Jan', 'Feb', 'Mar', 'Apr', 'May', 'Jun'],
        'Avg Price': [25000000, 26500000, 26000000, 28000000, 30000000, 32000000]
    })
    fig_trend = px.line(trend_data, x='Month', y='Avg Price', title="Regional Price Appreciation")
    st.plotly_chart(fig_trend, use_container_width=True)

# Dataset Exploration
st.divider()
st.subheader("Historical Sales Data")
try:
    df = pd.read_csv('data/house_prices.csv')
    st.dataframe(df.head(10), use_container_width=True)
    
    # Feature distribution
    fig_dist = px.histogram(df, x='Price', color='Location', title="Price Distribution by Location")
    st.plotly_chart(fig_dist, use_container_width=True)
except:
    st.info("Historical data will appear here once the CSV is loaded.")
