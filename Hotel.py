import streamlit as st
import pandas as pd
import plotly.express as px

st.set_page_config(
    page_title="Hotel Management Dashboard",
    page_icon="🏨",
    layout="wide"
)

st.markdown("""
<style>

.main{
background-color:#0e1117;
}

.big-font{
font-size:42px;
font-weight:bold;
text-align:center;
color:#00FFAA;
}

.small{
text-align:center;
font-size:18px;
color:white;
}

</style>
""", unsafe_allow_html=True)

st.markdown('<p class="big-font">🏨 Hotel Management Dashboard</p>', unsafe_allow_html=True)
st.markdown('<p class="small">Complete Hotel Analytics System</p>', unsafe_allow_html=True)

st.sidebar.header("Hotel Menu")

menu = st.sidebar.selectbox(
    "Select Module",
    [
        "Dashboard",
        "Rooms",
        "Guests",
        "Bookings",
        "Payments",
        "Staff"
    ]
)

rooms = pd.DataFrame({
    "Room":[101,102,103,104,105,106,107,108],
    "Type":["Deluxe","Standard","Suite","Deluxe","Suite","Standard","Deluxe","Suite"],
    "Price":[3000,2000,5000,3200,5500,2200,3500,6000],
    "Status":["Occupied","Available","Occupied","Available","Occupied","Available","Occupied","Available"]
})

bookings = pd.DataFrame({
    "Month":["Jan","Feb","Mar","Apr","May","Jun"],
    "Revenue":[200000,240000,180000,260000,300000,350000]
})

guests = pd.DataFrame({
    "Guest":["Rahul","Priya","Amit","Sneha","Rohan"],
    "Room":[101,104,103,108,105]
})

staff = pd.DataFrame({
    "Name":["John","Alex","Maria","David"],
    "Department":["Reception","Housekeeping","Restaurant","Security"]
})

if menu=="Dashboard":

    total_rooms = len(rooms)
    available = len(rooms[rooms["Status"]=="Available"])
    occupied = len(rooms[rooms["Status"]=="Occupied"])
    revenue = bookings["Revenue"].sum()

    c1,c2,c3,c4 = st.columns(4)

    c1.metric("Total Rooms",total_rooms)
    c2.metric("Available",available)
    c3.metric("Occupied",occupied)
    c4.metric("Revenue",f"₹{revenue:,}")

    st.subheader("Monthly Revenue")

    fig = px.line(
        bookings,
        x="Month",
        y="Revenue",
        markers=True,
        template="plotly_dark"
    )

    st.plotly_chart(fig,use_container_width=True)

    st.subheader("Room Status")

    fig2 = px.pie(
        rooms,
        names="Status",
        template="plotly_dark"
    )

    st.plotly_chart(fig2,use_container_width=True)

elif menu=="Rooms":

    st.subheader("Room Management")

    st.dataframe(rooms,use_container_width=True)

    fig = px.bar(
        rooms,
        x="Room",
        y="Price",
        color="Type",
        template="plotly_dark"
    )

    st.plotly_chart(fig,use_container_width=True)

elif menu=="Guests":

    st.subheader("Guest Details")

    st.dataframe(guests,use_container_width=True)

elif menu=="Bookings":

    st.subheader("Booking Analytics")

    st.dataframe(bookings)

    fig = px.bar(
        bookings,
        x="Month",
        y="Revenue",
        color="Revenue",
        template="plotly_dark"
    )

    st.plotly_chart(fig,use_container_width=True)

elif menu=="Payments":

    st.subheader("Payment Summary")

    st.metric("Total Revenue",f"₹{revenue:,}")

    fig = px.area(
        bookings,
        x="Month",
        y="Revenue",
        template="plotly_dark"
    )

    st.plotly_chart(fig,use_container_width=True)

elif menu=="Staff":

    st.subheader("Hotel Staff")

    st.dataframe(staff,use_container_width=True)

    fig = px.bar(
        staff,
        x="Department",
        color="Department",
        template="plotly_dark"
    )

    st.plotly_chart(fig,use_container_width=True)
