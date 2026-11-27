from flask import Flask, render_template_string
import pandas as pd

app = Flask(__name__)

@app.route("/")
def home():
    df = pd.read_csv("forecast_results.csv")

    table = df.to_html(
        index=False,
        classes="table",
        border=0
    )

    html = """
    <html>
    <head>
        <title>Sales Forecasting System</title>
        <style>
            body {
                font-family: Arial;
                background: #e8f5e9;
                text-align: center;
                padding: 30px;
            }
            h1 {
                color: #1b5e20;
            }
            .container {
                background: white;
                padding: 25px;
                border-radius: 12px;
                margin: auto;
                max-width: 900px;
            }
            table {
                margin: auto;
                border-collapse: collapse;
            }
            th, td {
                padding: 12px;
                border: 1px solid #ddd;
            }
            th {
                background: #2e7d32;
                color: white;
            }
            img {
                width: 90%;
                margin-top: 20px;
            }
        </style>
    </head>
    <body>
        <div class="container">
            <h1>Sales Forecasting System</h1>
            <h2>Future Sales Prediction</h2>
            {{ table|safe }}
            <h2>Sales Forecast Graph</h2>
            <img src="/static/sales_forecast.png">
        </div>
    </body>
    </html>
    """

    return render_template_string(html, table=table)


if __name__ == "__main__":
    app.run(debug=True)
</head>
</html>