import streamlit as st
import requests
from geopy.geocoders import Nominatim

# ---------------- PAGE CONFIG ----------------
st.set_page_config(page_title="Stormglass Weather App", layout="centered")

# ---------------- CUSTOM CSS ----------------
st.markdown("""
<style>
/* App background */
.stApp {
    background: linear-gradient(135deg, #0FA6D9, #690B99, #E7F4C3);
    color: white;
}

/* Title */
h1 {
    text-align: center;
    color: #ffffff;
}

/* Input box */
input {
    border-radius: 10px !important;
    padding: 10px !important;
    font-size: 16px !important;
}

/* Button */
div.stButton > button {
    background: linear-gradient(90deg, #ff512f, #dd2476);
    color: white;
    border-radius: 10px;
    height: 45px;
    width: 100%;
    font-size: 16px;
    font-weight: bold;
    border: none;
}

div.stButton > button:hover {
    background: linear-gradient(90deg, #dd2476, #ff512f);
    transform: scale(1.02);
}

/* Metric cards */
[data-testid="metric-container"] {
    background-color: rgba(255, 255, 255, 0.15);
    border-radius: 15px;
    padding: 15px;
    box-shadow: 0 4px 12px rgba(0,0,0,0.3);
    color: white;
}

/* Success box */
.stAlert {
    border-radius: 12px;
}

/* Footer spacing */
footer {visibility: hidden;}
</style>
""", unsafe_allow_html=True)
#
# ---------------- APP UI ----------------
st.title("🌩️ Stormglass Weather App")
st.markdown("<h4 style='text-align:center;'>Live Weather by City Name</h4>", unsafe_allow_html=True)

# Input
city = st.text_input("Enter City Name").strip()

# Stormglass API Key
API_KEY = "bda58aaa-eb89-11f0-a148-0242ac130003-bda58b0e-eb89-11f0-a148-0242ac130003"

# Convert city to latitude & longitude
def get_lat_lon(city):
    geolocator = Nominatim(user_agent="weather_app")
    location = geolocator.geocode(city)
    if location:
        return location.latitude, location.longitude
    return None, None

# Button Action
if st.button("Get Weather"):

    if not city:
        st.warning("Please enter a city name.")
        st.stop()

    lat, lon = get_lat_lon(city)

    if lat is None:
        st.error("City not found.")
        st.stop()

    url = (
        f"https://api.stormglass.io/v2/weather/point"
        f"?lat={lat}&lng={lon}"
        f"&params=airTemperature,humidity,cloudCover"
    )

    headers = {
        "Authorization": API_KEY
    }

    response = requests.get(url, headers=headers)
    data = response.json()

    if "hours" in data:
        weather = data["hours"][0]

        col1, col2, col3 = st.columns(3)

        col1.metric("🌡️ Temperature (°C)", weather["airTemperature"]["sg"])
        col2.metric("💧 Humidity (%)", weather["humidity"]["sg"])
        col3.metric("☁️ Cloud Cover (%)", weather["cloudCover"]["sg"])

        st.success(f"Weather in {city.title()}")

    else:
        st.error("Unable to fetch weather data.")
