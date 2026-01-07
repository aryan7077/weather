import streamlit as st
import requests
from geopy.geocoders import Nominatim

st.set_page_config(page_title="Stormglass Weather App")
st.title("🌩️ Stormglass Weather App")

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

if st.button("Get Weather"):
    if not city:
        st.warning("Please enter a city name.")
    else:
        lat, lon = get_lat_lon(city)

        if lat is None:
            st.error("City not found.")
        else:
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

                temperature = weather["airTemperature"]["sg"]
                humidity = weather["humidity"]["sg"]
                cloud = weather["cloudCover"]["sg"]

                st.success(f"Weather in {city}")
                st.metric("🌡️ Temperature (°C)", temperature)
                st.metric("💧 Humidity (%)", humidity)
                st.metric("☁️ Cloud Cover (%)", cloud)
            else:
                st.error("Unable to fetch weather data.")