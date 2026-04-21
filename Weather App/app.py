import streamlit as st
import requests
import pandas as pd

API_KEY = "db9629011f706503dcd48a769a974772"

st.title("🌦️ Weather App with Graph")
st.write("Enter city name (uppercase/lowercase both work)")

city = st.text_input("Enter City Name")

if st.button("Get Weather"):
    if city.strip() == "":
        st.error("Please enter a city name")
    else:
        # ✅ Handle upper/lowercase
        city = city.strip().title()

        url = f"http://api.openweathermap.org/data/2.5/weather?q={city}&appid={API_KEY}&units=metric"

        try:
            response = requests.get(url)
            data = response.json()

            if str(data.get("cod")) != "200":
                st.warning("⚠ City not found. Try correct spelling like 'Ahmednagar'")
            else:
                st.success(f"📍 {data['name']}, {data['sys']['country']}")

                temp = data['main']['temp']
                feels = data['main']['feels_like']
                humidity = data['main']['humidity']
                wind = data['wind']['speed']
                condition = data['weather'][0]['description']

                # ✅ Show data
                st.write(f"🌡 Temperature: {temp} °C")
                st.write(f"🤒 Feels Like: {feels} °C")
                st.write(f"💧 Humidity: {humidity}%")
                st.write(f"🌬 Wind Speed: {wind} m/s")
                st.write(f"☁ Condition: {condition}")

                # 📊 Create graph data
                chart_data = pd.DataFrame({
                    "Weather Parameter": ["Temperature", "Feels Like", "Humidity", "Wind Speed"],
                    "Value": [temp, feels, humidity, wind]
                })

                chart_data.set_index("Weather Parameter", inplace=True)

                # 📊 Display graph
                st.subheader("📊 Weather Graph")
                st.bar_chart(chart_data)

        except:
            st.error("❌ Failed to fetch weather data")