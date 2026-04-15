# Weather Data Analysis Dashboard

A full-stack web-based analytics dashboard that visualizes historical weather patterns for major cities in Tamil Nadu, India. The application provides insights into weather variables including Temperature, Humidity, Rainfall, and Wind Speed.

## Features

- **Descriptive Statistics:** Extrapolates key metrics (Mean, Median, Standard Deviation, Min, Max) for various weather features.
- **Correlation Matrix:** Analyzes the relationship between different weather variables (e.g., how rainfall impacts temperature and humidity).
- **Seasonal Trends:** Tracks and visualizes month-over-month averages to identify seasonal impacts across different cities.
- **City-wise Comparison:** Compares climatic conditions between cities like Chennai, Coimbatore, Madurai, and Salem.

## Tech Stack

- **Backend:** Python, Flask
- **Data Processing:** Pandas, NumPy
- **Frontend:** HTML5, CSS3, JavaScript (Vanilla)
- **Data Generation:** Python-based synthetic data generation

## File Structure

```
├── analyzer.py             # Data analysis logic (correlation, trends, stats)
├── app.py                  # Flask backend providing RESTful API endpoints
├── data_generator.py       # Script to generate synthetic historical weather data
├── requirements.txt        # Python package dependencies
├── tamilnadu_weather_data.csv # The generated dataset used for analysis
└── static                  # Client-side (frontend) assets
    ├── index.html          # Main web dashboard interface
    ├── css
    │   └── styles.css      # Custom styling and layout
    └── js
        └── app.js          # Logic for fetching API data and rendering visuals
```

## Setup & Installation

1. Clone this repository to your local machine.
2. Install the required Python dependencies:
   ```bash
   pip install -r requirements.txt
   ```
3. *(Optional)* If you want to generate fresh data, run:
   ```bash
   python data_generator.py
   ```
4. Start the Flask server:
   ```bash
   python app.py
   ```
5. Open your web browser and navigate to `http://127.0.0.1:5000` to view the dashboard.
