# Sales-Forecasting-System
Sales Forecasting System using Python, Random Forest Regression, Machine Learning and Flask Web Application.
:::writing{variant="document" id="62841"}
# Sales Forecasting System

## Project Overview
The Sales Forecasting System is a machine learning-based application that predicts future sales using historical sales data. It uses Random Forest Regression to forecast sales for the next 30 days and Flask to display the predictions through a web interface.

## Technologies Used
- Python
- Pandas
- NumPy
- Matplotlib
- Scikit-learn
- Random Forest Regression
- Flask
- HTML and CSS

## Features
- Generates sample historical sales data.
- Trains a Random Forest Regression model.
- Evaluates model performance using Mean Absolute Error (MAE).
- Predicts sales for the next 30 days.
- Displays historical and predicted sales graphically.
- Saves sales data and forecast results as CSV files.
- Provides a Flask-based web dashboard.

## Project Structure
```text
Sales-Forecasting-System/
├── sales_forecasting.py
├── app.py
├── requirements.txt
├── README.md
└── static/
    └── sales_forecast.png
```

## Installation

1. Clone the repository:
```bash
git clone YOUR_GITHUB_REPOSITORY_URL
```

2. Navigate to the project folder:
```bash
cd Sales-Forecasting-System
```

3. Install dependencies:
```bash
pip install -r requirements.txt
```

## Run the Project

First, generate the sales forecast:
```bash
python sales_forecasting.py
```

Then start the Flask application:
```bash
python app.py
```

Open your browser and visit:
`http://127.0.0.1:5000/`

## Output
- 30-day sales predictions.
- Historical sales dataset.
- Forecast results CSV file.
- Sales forecasting graph.
- Interactive Flask dashboard.

## Author
Your Name

## License
MIT License
:::
