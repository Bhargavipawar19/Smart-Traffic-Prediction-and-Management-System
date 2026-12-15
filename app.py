
import streamlit as st
import pandas as pd
import joblib
from datetime import datetime

# Load trained models
model_data = joblib.load("models/smart_traffic_models.pkl")

regression_model = model_data["regression_model"]
classification_model = model_data["classification_model"]
feature_columns = model_data["feature_columns"]

low_limit = model_data["low_limit"]
high_limit = model_data["high_limit"]

# Page configuration
st.set_page_config(
    page_title="Smart Traffic Prediction System",
    page_icon="🚦",
    layout="wide"
)
# ==========================================
# PROFESSIONAL SIDEBAR
# ==========================================

st.sidebar.title("🚦 Smart Traffic System")

st.sidebar.markdown("---")

st.sidebar.subheader("📌 Project Information")

st.sidebar.write("AI-Based Smart Traffic Prediction and Management System")

st.sidebar.markdown("---")

st.sidebar.subheader("🤖 Machine Learning")

st.sidebar.write("Model: Random Forest")

st.sidebar.write("Regression: Traffic Volume Prediction")

st.sidebar.write("Classification: Congestion Level")

st.sidebar.markdown("---")

st.sidebar.subheader("📊 Available Features")

st.sidebar.write("✔ Traffic Prediction")
st.sidebar.write("✔ Historical Analysis")
st.sidebar.write("✔ Traffic Insights")
st.sidebar.write("✔ Management Suggestions")

st.sidebar.markdown("---")

st.sidebar.caption("Developed as a Machine Learning Project")

# Dashboard heading
st.title("🚦 AI-Based Smart Traffic Prediction and Management System")
st.write("Predict traffic volume and identify congestion using Machine Learning.")
# ==========================================
# DASHBOARD KPI CARDS
# ==========================================

st.subheader("📊 System Overview")

kpi1, kpi2 = st.columns(2)

with kpi1:
    st.metric("ML Algorithm", "Random Forest")

with kpi2:
    st.metric("Congestion Levels", "3")

kpi3, kpi4 = st.columns(2)

with kpi3:
    st.metric("Regression R² Score", "94.40%")

with kpi4:
    st.metric("Classification Accuracy", "84.10%")

st.divider()

# User inputs
st.header("Enter Traffic and Weather Details")

col1, col2 = st.columns(2)

with col1:
    selected_date = st.date_input("Select Date", value=datetime.today().date())
    hour = st.slider("Hour of the Day", 0, 23, 8)
    air_pollution_index = st.number_input("Air Pollution Index", 0, 500, 100)
    humidity = st.number_input("Humidity", 0, 100, 50)
    wind_speed = st.number_input("Wind Speed", 0, 100, 5)
    wind_direction = st.number_input("Wind Direction", 0, 360, 180)
    visibility_in_miles = st.number_input("Visibility (miles)", 0, 100, 10)

with col2:
    temperature = st.number_input("Temperature", -50.0, 60.0, 20.0)
    dew_point = st.number_input("Dew Point", -50.0, 60.0, 10.0)
    rain_p_h = st.number_input("Rain (mm/hr)", 0.0, 100.0, 0.0)
    snow_p_h = st.number_input("Snow (mm/hr)", 0.0, 100.0, 0.0)
    clouds_all = st.slider("Cloud Coverage (%)", 0, 100, 40)

    holiday = st.selectbox(
        "Holiday",
        [
            "No Holiday",
            "Christmas Day",
            "Columbus Day",
            "Independence Day",
            "Labor Day",
            "Martin Luther King Jr Day",
            "Memorial Day",
            "New Years Day",
            "State Fair",
            "Thanksgiving Day",
            "Veterans Day",
            "Washingtons Birthday"
        ]
    )

weather_type = st.selectbox(
    "Weather Type",
    [
        "Clear", "Clouds", "Drizzle", "Fog", "Haze",
        "Mist", "Rain", "Smoke", "Snow", "Squall", "Thunderstorm"
    ]
)

# Prediction button
if st.button("Predict Traffic", type="primary"):

    # Prepare input values
    input_data = {
        "air_pollution_index": air_pollution_index,
        "humidity": humidity,
        "wind_speed": wind_speed,
        "wind_direction": wind_direction,
        "visibility_in_miles": visibility_in_miles,
        "dew_point": dew_point,
        "temperature": temperature,
        "rain_p_h": rain_p_h,
        "snow_p_h": snow_p_h,
        "clouds_all": clouds_all,
        "hour": hour,
        "day": selected_date.day,
        "month": selected_date.month,
        "day_of_week": selected_date.weekday()
    }

    # Add holiday features
    for h in [
        "Christmas Day", "Columbus Day", "Independence Day",
        "Labor Day", "Martin Luther King Jr Day", "Memorial Day",
        "New Years Day", "No Holiday", "State Fair",
        "Thanksgiving Day", "Veterans Day", "Washingtons Birthday"
    ]:
        input_data["is_holiday_" + h] = int(holiday == h)

    # Add weather features
    for w in [
        "Clear", "Clouds", "Drizzle", "Fog", "Haze",
        "Mist", "Rain", "Smoke", "Snow", "Squall", "Thunderstorm"
    ]:
        input_data["weather_type_" + w] = int(weather_type == w)

    # Arrange features in training order
    input_df = pd.DataFrame([input_data])
    input_df = input_df.reindex(columns=feature_columns, fill_value=0)

    # Make predictions
    predicted_volume = regression_model.predict(input_df)[0]
    predicted_class = classification_model.predict(input_df)[0]

    # Save predictions
    st.session_state["predicted_volume"] = float(predicted_volume)
    st.session_state["predicted_class"] = str(predicted_class)

    st.divider()
    st.header("Traffic Prediction Results")

    result1, result2 = st.columns(2)

    with result1:
        st.metric("Predicted Traffic Volume", f"{predicted_volume:.0f} vehicles")

    with result2:
        st.metric("Congestion Level", str(predicted_class))
        # Traffic Gauge Chart
    import plotly.graph_objects as go

    st.subheader("🚦 Traffic Volume Gauge")

    gauge_fig = go.Figure(go.Indicator(
        mode="gauge+number",
        value=predicted_volume,
        title={"text": "Predicted Traffic Volume"},
        gauge={
            "axis": {"range": [0, 7500]},
            "bar": {"color": "blue"},
            "steps": [
                {"range": [0, low_limit], "color": "lightgreen"},
                {"range": [low_limit, high_limit], "color": "yellow"},
                {"range": [high_limit, 7500], "color": "lightcoral"}
            ],
            "threshold": {
                "line": {"color": "black", "width": 4},
                "thickness": 0.75,
                "value": predicted_volume
            }
        }
    ))

    st.plotly_chart(gauge_fig, use_container_width=True)
        # Congestion Level Visual Indicator

    st.subheader("🚦 Current Congestion Status")

    if predicted_class == "High":
        st.error("🔴 HIGH CONGESTION - Heavy Traffic Expected")

    elif predicted_class == "Medium":
        st.warning("🟡 MEDIUM CONGESTION - Moderate Traffic Expected")

    else:
        st.success("🟢 LOW CONGESTION - Smooth Traffic Expected")
    # Smart recommendations
    st.subheader("Smart Traffic Recommendations")

    if predicted_class == "High":
        st.error("High Traffic Congestion Expected!")
        st.write("- Use alternative routes where available.")
        st.write("- Consider increasing traffic monitoring.")
        st.write("- Plan additional traffic management support.")

    elif predicted_class == "Medium":
        st.warning("Moderate Traffic Expected.")
        st.write("- Monitor traffic flow.")
        st.write("- Encourage balanced route usage.")

    else:
        st.success("Low Traffic Expected.")
        st.write("- Traffic flow is expected to be smooth.")
        st.write("- Normal traffic monitoring is sufficient.")

    st.caption("Predictions are based on the trained historical traffic dataset.")


# ==========================================
# HISTORICAL TRAFFIC ANALYSIS
# ==========================================

import plotly.express as px

st.divider()
st.header("📊 Historical Traffic Analysis")

# Load historical dataset
history_path = r"C:\Users\bharg\Downloads\Train.csv\Train.csv"

df_history = pd.read_csv(history_path)

df_history["date_time"] = pd.to_datetime(df_history["date_time"])

# Extract date features
df_history["hour"] = df_history["date_time"].dt.hour
df_history["day_name"] = df_history["date_time"].dt.day_name()
df_history["month_name"] = df_history["date_time"].dt.month_name()

# 1. Hourly Traffic
hourly_traffic = df_history.groupby("hour")["traffic_volume"].mean().reset_index()

fig1 = px.line(
    hourly_traffic,
    x="hour",
    y="traffic_volume",
    title="Average Traffic by Hour"
)

st.plotly_chart(fig1, use_container_width=True)


# 2. Daily Traffic
daily_traffic = df_history.groupby("day_name")["traffic_volume"].mean().reset_index()

day_order = [
    "Monday", "Tuesday", "Wednesday", "Thursday",
    "Friday", "Saturday", "Sunday"
]

daily_traffic["day_name"] = pd.Categorical(
    daily_traffic["day_name"],
    categories=day_order,
    ordered=True
)

daily_traffic = daily_traffic.sort_values("day_name")

fig2 = px.bar(
    daily_traffic,
    x="day_name",
    y="traffic_volume",
    title="Average Traffic by Day"
)

st.plotly_chart(fig2, use_container_width=True)


# 3. Monthly Traffic
monthly_traffic = df_history.groupby("month_name")["traffic_volume"].mean().reset_index()

month_order = [
    "January", "February", "March", "April",
    "May", "June", "July", "August",
    "September", "October", "November", "December"
]

monthly_traffic["month_name"] = pd.Categorical(
    monthly_traffic["month_name"],
    categories=month_order,
    ordered=True
)

monthly_traffic = monthly_traffic.sort_values("month_name")

fig3 = px.bar(
    monthly_traffic,
    x="month_name",
    y="traffic_volume",
    title="Average Traffic by Month"
)

st.plotly_chart(fig3, use_container_width=True)


# 4. Weather vs Traffic
weather_traffic = df_history.groupby("weather_type")["traffic_volume"].mean().reset_index()

fig4 = px.bar(
    weather_traffic,
    x="weather_type",
    y="traffic_volume",
    title="Weather Condition vs Traffic"
)

st.plotly_chart(fig4, use_container_width=True)


# 5. Traffic Distribution
def classify_traffic(volume):
    if volume <= low_limit:
        return "Low"
    elif volume <= high_limit:
        return "Medium"
    else:
        return "High"

df_history["traffic_category"] = df_history["traffic_volume"].apply(classify_traffic)

category_count = df_history["traffic_category"].value_counts().reset_index()
category_count.columns = ["Traffic Level", "Count"]

fig5 = px.pie(
    category_count,
    names="Traffic Level",
    values="Count",
    title="Traffic Level Distribution",
    hole=0.4
)

st.plotly_chart(fig5, use_container_width=True)

st.success("Historical Traffic Analysis Loaded Successfully!")
# ==========================================
# SMART TRAFFIC PATTERN INSIGHTS
# ==========================================

st.divider()
st.header("🧠 Smart Traffic Pattern Insights")

# Calculate traffic patterns
peak_hour = hourly_traffic.loc[
    hourly_traffic["traffic_volume"].idxmax()
]

busiest_day = daily_traffic.loc[
    daily_traffic["traffic_volume"].idxmax()
]

busiest_month = monthly_traffic.loc[
    monthly_traffic["traffic_volume"].idxmax()
]

highest_weather = weather_traffic.loc[
    weather_traffic["traffic_volume"].idxmax()
]

# Display insights
col1, col2 = st.columns(2)

with col1:
    st.metric(
        "Peak Traffic Hour",
        f"{int(peak_hour['hour'])}:00"
    )

    st.metric(
        "Busiest Day",
        str(busiest_day["day_name"])
    )

with col2:
    st.metric(
        "Busiest Month",
        str(busiest_month["month_name"])
    )

    st.metric(
        "Highest Traffic Weather",
        str(highest_weather["weather_type"])
    )

st.subheader("📌 Key Observations")

st.write(
    f"- Peak traffic occurs at {int(peak_hour['hour'])}:00."
)

st.write(
    f"- {busiest_day['day_name']} has the highest average daily traffic."
)

st.write(
    f"- {busiest_month['month_name']} has the highest average monthly traffic."
)

st.write(
    f"- {highest_weather['weather_type']} has the highest average traffic among weather categories."
)

st.caption(
    "These insights are calculated from the historical traffic dataset."
)
# ==========================================
# DOWNLOAD TRAFFIC ANALYSIS REPORT
# ==========================================

st.divider()
st.header("📥 Download Traffic Analysis Report")

report_data = df_history.copy()

csv_data = report_data.to_csv(index=False).encode("utf-8")

st.download_button(
    label="Download Traffic Report (CSV)",
    data=csv_data,
    file_name="Smart_Traffic_Analysis_Report.csv",
    mime="text/csv"
)
# ==========================================
# SMART TRAFFIC MANAGEMENT SUGGESTIONS
# ==========================================

st.divider()
st.header("🚦 Smart Traffic Management Suggestions")

if st.button("Generate Traffic Management Suggestions"):

    if "predicted_class" not in st.session_state:

        st.warning("Please click Predict Traffic first.")

    else:

        predicted_class_saved = st.session_state["predicted_class"]
        predicted_volume_saved = st.session_state["predicted_volume"]

        st.subheader("Traffic Management Report")

        st.metric(
            "Predicted Traffic Volume",
            f"{predicted_volume_saved:.0f} vehicles"
        )

        if predicted_class_saved == "High":

            st.error("⚠️ High Traffic Congestion Expected!")

            st.write("1. Increase traffic monitoring in busy areas.")
            st.write("2. Suggest alternative routes to commuters.")
            st.write("3. Consider additional traffic management staff.")
            st.write("4. Coordinate traffic signal management.")

        elif predicted_class_saved == "Medium":

            st.warning("⚠️ Moderate Traffic Expected.")

            st.write("1. Monitor traffic flow regularly.")
            st.write("2. Encourage commuters to use alternative routes.")
            st.write("3. Maintain normal traffic management support.")

        else:

            st.success("✅ Low Traffic Expected.")

            st.write("1. Normal traffic monitoring is sufficient.")
            st.write("2. Maintain smooth traffic movement.")
            st.write("3. No additional traffic management support is indicated.")

        st.caption(
            "These are advisory suggestions based on historical-data predictions, "
            "not live traffic control instructions."
        )
# ==========================================
# RANDOM FOREST MODEL PERFORMANCE
# ==========================================

st.divider()
st.header("🤖 Random Forest Model Performance")

st.write(
    "The Random Forest model is evaluated using "
    "chronological train-test split."
)

col1, col2 = st.columns(2)

with col1:
    st.metric("MAE", "287.86")
    st.metric("RMSE", "462.35")

with col2:
    st.metric("R² Score", "94.40%")
    st.metric("Classification Accuracy", "84.10%")

st.subheader("📌 Performance Summary")

st.success(
    "The Random Forest Regression model achieved an R² score of 94.40%, "
    "indicating strong predictive performance on the chronological test data."
)

st.info(
    "The Random Forest Classification model achieved 84.10% accuracy "
    "in predicting Low, Medium and High traffic congestion."
)
# ==========================================
# ABOUT PROJECT
# ==========================================

st.divider()
st.header("ℹ️ About This Project")

st.write(
    """
    The AI-Based Smart Traffic Prediction and Management System
    is a Machine Learning based application designed to predict
    traffic volume and identify congestion levels.

    It analyzes historical traffic and weather information to
    estimate traffic conditions and provide traffic management
    suggestions.
    """
)

st.subheader("🎯 Project Objectives")

st.write("1. Predict traffic volume using Machine Learning.")
st.write("2. Classify traffic into Low, Medium and High congestion.")
st.write("3. Analyze historical traffic patterns.")
st.write("4. Provide traffic management suggestions.")
st.write("5. Visualize traffic data through an interactive dashboard.")

st.subheader("💻 Technologies Used")

tech1, tech2 = st.columns(2)

with tech1:
    st.write("✔ Python")
    st.write("✔ Pandas")
    st.write("✔ Scikit-learn")

with tech2:
    st.write("✔ Streamlit")
    st.write("✔ Plotly")
    st.write("✔ Joblib")

st.subheader("🤖 Machine Learning Models")

st.write("• Random Forest Regressor – Traffic Volume Prediction")
st.write("• Random Forest Classifier – Congestion Classification")

st.subheader("📂 Dataset Information")

st.write("• Total Records: 33,750")
st.write("• Total Original Features: 15")
st.write("• Data Type: Historical Traffic and Weather Data")

st.info(
    "Note: Predictions are based on historical data. "
    "The system does not currently use live traffic feeds."
)

st.caption("AI-Based Smart Traffic Prediction and Management System")

