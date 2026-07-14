# Live Global Weather Power BI Dashboard

## Description
This project features a Power BI dashboard that visualizes live global weather data. A Python script (`api.py`) runs in the background, continuously fetching real-time weather information for over 80 major cities worldwide using the OpenWeatherMap API. The data is updated every 30 minutes and saved to a local CSV file, which feeds directly into the interactive Power BI dashboard (`project_dashboard.pbix`).

## Features
- **Live Data Collection**: Python script collects temperature (C), feels like temperature, humidity, pressure, wind speed, and general weather descriptions.
- **Global Coverage**: Monitors weather conditions across major cities in North America, Europe, Asia, and more.
- **Automated Updates**: Data refreshes automatically every 30 minutes.
- **Interactive Visualization**: Power BI dashboard provides a clear, interactive view of the global weather patterns.

## Repository Contents
- `api.py`: The Python data collection script.
- `weather_live.csv`: The dataset generated and updated by the script.
- `project_dashboard.pbix`: The Power BI dashboard file.
- `KM00421report.pdf`: Project report and documentation.
- `fluffy-clouds-windy-sky-with-sun.jpg`: Asset used in the project.

## Setup Instructions
1. Clone the repository.
2. Install Python dependencies:
   ```bash
   pip install requests pandas
   ```
3. Run the Python script to start fetching data:
   ```bash
   python api.py
   ```
4. Open `project_dashboard.pbix` in Power BI Desktop to view the dashboard. Refresh the dataset to see the latest weather data gathered by the script.

## Note
The Python script currently uses a hardcoded OpenWeatherMap API key. For production use, it is recommended to use environment variables for better security.
