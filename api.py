import requests
import pandas as pd
from datetime import datetime
import os
import time

API_KEY = "49182b32acafce03bb0c82e6842b9f43"

cities = [
    "Delhi","Mumbai","Bangalore","Chennai","Kolkata","Hyderabad","Pune","Ahmedabad",
    "Jaipur","Chandigarh","Lucknow","Kanpur","Indore","Bhopal","Nagpur","Patna", "Ranchi",
    "Guwahati","Bhubaneswar","Raipur","Dehradun","Shimla","Srinagar","Jammu", "Amritsar",
    "Ludhiana","Jalandhar","Noida","Gurgaon","Faridabad","Ghaziabad", "Meerut","Agra","Varanasi",
    "Prayagraj","London","Manchester","Birmingham","Paris","Marseille","Lyon","Berlin","Munich",
    "Hamburg","Frankfurt","Rome","Milan","Naples","Venice","Madrid","Barcelona", "Valencia",
    "Lisbon","Porto","Amsterdam","Rotterdam","Brussels","Antwerp", "Vienna","Salzburg",
    "Prague","Warsaw","Krakow","Budapest","Athens","Thessaloniki", "Stockholm","Oslo",
    "Copenhagen","Helsinki","New York","Los Angeles","Chicago","Houston","Phoenix",
    "San Francisco","San Diego", "San Jose","Seattle","Boston","Washington","Miami",
    "Orlando","Atlanta","Dallas", "Austin","Denver","Las Vegas","Toronto","Vancouver","Montreal","Calgary",
    "Mexico City","Guadalajara","Monterrey","Sao Paulo","Rio de Janeiro", "Buenos Aires","Santiago","Lima"
]

file_path = r"C:\Users\HP\OneDrive\Desktop\Power Bi\dashboard\weather_live.csv"

print("⏳ Weather data collector started...")

while True:
    rows = []
    run_time = datetime.now()
    print(f"\n🔄 Fetching data at {run_time}")

    for city in cities:
        url = f"https://api.openweathermap.org/data/2.5/weather?q={city}&units=metric&appid={API_KEY}"
        res = requests.get(url).json()

        if res.get("cod") != 200:
            print(f"❌ {city}: {res.get('message')}")
            continue

        rows.append({
            "City": city,
            "Temperature_C": res["main"]["temp"],
            "Feels_Like_C": res["main"]["feels_like"],
            "Humidity": res["main"]["humidity"],
            "Pressure": res["main"]["pressure"],
            "Wind_Speed": res["wind"]["speed"],
            "Weather": res["weather"][0]["main"],
            "Description": res["weather"][0]["description"],
            "Timestamp": run_time
        })

    df_new = pd.DataFrame(rows)

    if os.path.exists(file_path):
        df_old = pd.read_csv(file_path)
        df_final = pd.concat([df_old, df_new], ignore_index=True)
    else:
        df_final = df_new

    df_final.to_csv(file_path, index=False)

    print(f"✅ Added {len(df_new)} rows | Total rows: {len(df_final)}")
    print("⏸ Sleeping for 30 minutes...\n")

    time.sleep(1800)  # 30 minutes
