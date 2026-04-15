import pandas as pd
import numpy as np
import random
from datetime import timedelta, date

def generate_tamil_nadu_weather_data(filename="tamilnadu_weather_data.csv", years=5):
    cities = ["Chennai", "Coimbatore", "Madurai", "Salem"]
    
    # Tamil Nadu climate profiles roughly by month
    # Chennai: Hot & humid, rainy in Oct-Dec (NE Monsoon)
    # Coimbatore: Pleasant, rain from SW Monsoon (Jun-Aug)
    # Madurai: Very hot, dry
    # Salem: Moderate to Hot
    
    start_date = date.today() - timedelta(days=365 * years)
    end_date = date.today()
    
    dates = pd.date_range(start_date, end_date, freq='D')
    
    data = []
    
    for city in cities:
        for d in dates:
            month = d.month
            
            # Base temperature
            if city in ["Chennai", "Madurai"]:
                temp_base = 30 + (5 if month in [4, 5, 6] else 0) - (4 if month in [11, 12, 1] else 0)
                humidity_base = 75 if city == "Chennai" else 55
            elif city == "Coimbatore":
                temp_base = 25 + (4 if month in [4, 5] else 0) - (3 if month in [11, 12, 1] else 0)
                humidity_base = 60
            else: # Salem
                temp_base = 28 + (5 if month in [4, 5] else 0) - (4 if month in [11, 12, 1] else 0)
                humidity_base = 65

            temp = temp_base + np.random.normal(0, 2.5) # daily fluctuation
            humidity = humidity_base + np.random.normal(0, 10)
            
            # Rainfall logic
            rainfall = 0
            is_raining = False
            
            if city == "Chennai" and month in [10, 11, 12]:
                is_raining = random.random() < 0.3
            elif city == "Coimbatore" and month in [6, 7, 8]:
                is_raining = random.random() < 0.4
            elif month in [9, 10, 11]: # general rain
                is_raining = random.random() < 0.2
                
            if is_raining:
                rainfall = max(0, np.random.normal(20, 15))
                temp -= np.random.uniform(2, 5) # Rain drops temp
                humidity += np.random.uniform(10, 20) # Rain increases humidity
                
            humidity = min(100, max(20, humidity)) # Clamp humidity
            temp = min(48, max(15, temp)) # Clamp temp
            
            # Wind speed in km/h
            wind_speed = np.random.normal(12, 5)
            if is_raining:
                wind_speed += np.random.uniform(5, 10)
            wind_speed = max(0, wind_speed)
            
            data.append([d.strftime("%Y-%m-%d"), city, round(temp, 1), round(humidity, 1), round(rainfall, 1), round(wind_speed, 1)])

    df = pd.DataFrame(data, columns=["Date", "City", "Temperature_C", "Humidity_Pct", "Rainfall_mm", "Wind_Speed_kmh"])
    df.to_csv(filename, index=False)
    print(f"Data generated successfully: {filename}")

if __name__ == "__main__":
    generate_tamil_nadu_weather_data()
