import streamlit as st
import pandas as pd
import plotly.express as px

# 1. Page Configuration
st.set_page_config(
    page_title="Hotel Management Analytics",
    page_icon="🏨",
    layout="wide"
)

st.title("🏨 Hotel Management Services Dashboard")
st.markdown("Real-time tracking of room inventory, guests, and revenue metrics.")
st.markdown("---")

# 2. Sidebar for Data Input (Simulating live data source input)
st.sidebar.header("📥 Live Data Controls")

total_rooms = st.sidebar.number_input("Total Rooms Inventory", min_value=1, value=150, step=1)
occupied_rooms = st.sidebar.number_input("Occupied Rooms", min_value=0, max_value=total_rooms, value=105, step=1)
total_guests = st.sidebar.number_input("Total Guests Checked In", min_value=0, value=180, step=1)
todays_bookings = st.sidebar.number_input("Today's New Bookings", min_value=0, value=12, step=1)
avg_room_rate = st.sidebar.number_input("Average Daily Room Rate ($)", min_value=0.0, value=145.0, step=5.0)
avg_rating = st.sidebar.slider("Average Guest Rating", min_value=1.0, max_value=5.0, value=4.7, step=0.1)

# 3. Dynamic Calculations
available_rooms = total_rooms - occupied_rooms
occupancy_rate = (occupied_rooms / total_rooms) * 100 if total_rooms > 0 else 0
total_revenue = occupied_rooms * avg_room_rate

# 4. Main Dashboard KPIs Layout
col1, col2, col3, col4 = st.columns(4)

with col1:
    st.metric(label="🏨 Total Rooms", value=total_rooms)
    st.metric(label="📅 Today's Bookings", value=todays_bookings)

with col2:
    st.metric(label="🛏️ Available Rooms", value=available_rooms)
    st.metric(label="💰 Total Revenue", value=f"${total_revenue:,.2f}")

with col3:
    st.metric(label="🔑 Occupied Rooms", value=occupied_rooms)
    st.metric(label="⭐ Average Rating", value=f"{avg_rating} / 5.0")

with col4:
    st.metric(label="👥 Total Guests", value=total_guests)
    st.metric(label="📊 Occupancy Rate", value=f"{occupancy_rate:.1f}%")

st.markdown("---")

# 5. Visual Analytics Section
st.subheader("📈 Room Inventory Breakdown")

chart_data = pd.DataFrame({
    "Status": ["Occupied Rooms", "Available Rooms"],
    "Count": [occupied_rooms, available_rooms]
})

fig = px.pie(
    chart_data, 
    names="Status", 
    values="Count", 
    color="Status",
    color_discrete_map={"Occupied Rooms": "#ef553b", "Available Rooms": "#636efa"},
    hole=0.4
)

fig.update_layout(margin=dict(t=0, b=0, l=0, r=0))
st.plotly_chart(fig, use_container_width=True)
