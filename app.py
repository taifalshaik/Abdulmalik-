
from flask import Flask, render_template, request
import yfinance as yf
import pandas as pd
import ta
from datetime import datetime

app = Flask(__name__)

def get_data(symbol):
    df = yf.Ticker(symbol).history(period="1y")
    df['RSI'] = ta.momentum.RSIIndicator(df['Close']).rsi()
    macd = ta.trend.MACD(df['Close'])
    df['MACD'] = macd.macd_diff()
    return df

@app.route("/", methods=["GET", "POST"])
def index():
    data = None
    symbol = None
    error = None
    if request.method == "POST":
        symbol = request.form.get("symbol", "").upper().strip()
        try:
            data = get_data(symbol)
            data = data.tail(30).reset_index()[['Date', 'Close', 'RSI', 'MACD']]
            data['Date'] = data['Date'].dt.strftime('%Y-%m-%d')
        except Exception as e:
            error = str(e)
    return render_template("index.html", data=data, symbol=symbol, error=error)

if __name__ == "__main__":
    app.run(debug=True)
