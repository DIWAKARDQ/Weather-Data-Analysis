import pandas as pd
import json

class WeatherAnalyzer:
    def __init__(self, data_file="tamilnadu_weather_data.csv"):
        try:
            self.df = pd.read_csv(data_file)
            self.df['Date'] = pd.to_datetime(self.df['Date'])
            self.df['Month'] = self.df['Date'].dt.month
            self.df['Year'] = self.df['Date'].dt.year
        except FileNotFoundError:
            self.df = None

    def get_descriptive_stats(self):
        if self.df is None:
            return {}
            
        stats = {}
        vars_to_analyze = ["Temperature_C", "Humidity_Pct", "Rainfall_mm", "Wind_Speed_kmh"]
        
        for v in vars_to_analyze:
            stats[v] = {
                "Mean": round(self.df[v].mean(), 2),
                "Median": round(self.df[v].median(), 2),
                "Std_Dev": round(self.df[v].std(), 2),
                "Min": round(self.df[v].min(), 2),
                "Max": round(self.df[v].max(), 2)
            }
        
        # Overall totals
        stats['Total_Records'] = len(self.df)
        stats['Cities'] = list(self.df['City'].unique())
        return stats

    def get_correlation_matrix(self):
        if self.df is None:
            return {}
            
        vars_to_analyze = ["Temperature_C", "Humidity_Pct", "Rainfall_mm", "Wind_Speed_kmh"]
        corr = self.df[vars_to_analyze].corr()
        # Convert to dictionary format
        corr_dict = {}
        for row in corr.index:
            corr_dict[row] = {}
            for col in corr.columns:
                corr_dict[row][col] = round(corr.loc[row, col], 3)
                
        return corr_dict

    def get_seasonal_trends(self):
        if self.df is None:
            return {}
            
        # Group by month and calculate averages
        monthly_avg = self.df.groupby('Month')[["Temperature_C", "Humidity_Pct", "Rainfall_mm", "Wind_Speed_kmh"]].mean().round(2).reset_index()
        
        # Month names for frontend
        month_names = {1:'Jan', 2:'Feb', 3:'Mar', 4:'Apr', 5:'May', 6:'Jun', 7:'Jul', 8:'Aug', 9:'Sep', 10:'Oct', 11:'Nov', 12:'Dec'}
        monthly_avg['MonthName'] = monthly_avg['Month'].map(month_names)
        
        trends = {
            "Months": monthly_avg['MonthName'].tolist(),
            "Temperature_C": monthly_avg['Temperature_C'].tolist(),
            "Humidity_Pct": monthly_avg['Humidity_Pct'].tolist(),
            "Rainfall_mm": monthly_avg['Rainfall_mm'].tolist(),
            "Wind_Speed_kmh": monthly_avg['Wind_Speed_kmh'].tolist()
        }
        return trends
        
    def get_city_comparison(self):
        if self.df is None:
            return {}
        
        city_avg = self.df.groupby('City')[["Temperature_C", "Humidity_Pct", "Rainfall_mm"]].mean().round(2).reset_index()
        return {
            "Cities": city_avg['City'].tolist(),
            "Temperature_C": city_avg['Temperature_C'].tolist(),
            "Humidity_Pct": city_avg['Humidity_Pct'].tolist(),
            "Rainfall_mm": city_avg['Rainfall_mm'].tolist()
        }
