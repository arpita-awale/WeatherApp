import requests
import streamlit as st

st.set_page_config(
    page_title="Weather App",
    page_icon="🌦️"
)

st.title("🌦️ Weather App")

city = st.text_input("Enter City Name")

if st.button("Get Weather"):

    url = f"https://wttr.in/{city}?format=j1"

    response = requests.get(url)

    if response.status_code == 200:

        data = response.json()

        current = data["current_condition"][0]

        st.success("Weather Data Found!")

        st.write(f"🌡️ Temperature: {current['temp_C']} °C")
        st.write(f"💧 Humidity: {current['humidity']} %")
        st.write(f"🌬️ Wind Speed: {current['windspeedKmph']} km/h")
        st.write(f"☁️ Weather: {current['weatherDesc'][0]['value']}")

    else:
        st.error("Unable to fetch weather data.")