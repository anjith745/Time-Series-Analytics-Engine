
# Time Series Analytics Engine

## Project Overview

The Time Series Analytics Engine is a Python-based
application designed to store, process, analyze and
visualize timestamp-based data.

The project includes a command-line analytics engine
and an interactive web dashboard developed using Streamlit.

## Project Features

- Timestamp-based data ingestion
- Range querying
- Average calculation
- Minimum and maximum calculation
- JSON data export
- Interactive web dashboard
- Manual data insertion
- CSV dataset uploading
- Line and bar chart visualization
- JSON and CSV downloading
- Empty range handling

## Technologies Used

- Python
- Streamlit
- Pandas
- JSON
- CSV
- Visual Studio Code

## Project Structure

- main.py - Core analytics engine
- app.py - Interactive web dashboard
- input.txt - Sample input commands
- output.json - Generated analytics results
- sample_data.csv - Sample CSV dataset
- requirements.txt - Project dependencies
- README.md - Project documentation

## Installation

Install the required libraries:

    pip install -r requirements.txt

## Run the Analytics Engine

Using Windows PowerShell:

    Get-Content input.txt | py main.py

## Run the Web Dashboard

    py -m streamlit run app.py

Open the following URL in your browser:

    http://localhost:8501

## Applications

- Sensor data monitoring
- Weather data analysis
- Financial data analysis
- IoT data processing
- Industrial monitoring

## Limitations

Dashboard data changes are stored temporarily
during the active session.

## Future Enhancements

- Real-time data streaming
- Database integration
- Predictive analytics
- Cloud deployment

## Conclusion

The Time Series Analytics Engine provides a simple
and interactive solution for processing, analyzing
and visualizing time series data.
 