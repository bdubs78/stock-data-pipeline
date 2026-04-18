# Stock Data Processing Pipeline (Python)

## Overview
This project is a simple Python-based data pipeline that ingests, processes, and analyzes stock price data. It demonstrates core data engineering and financial analysis concepts including time-series transformations and feature engineering.

## Features
- Reads stock price data from a CSV file
- Calculates daily returns
- Computes 5-day moving averages
- Outputs processed data to a new CSV file

## Technologies Used
- Python
- CSV file handling
- Basic data processing and transformation

## How It Works
1. Input: Raw stock price data (`stock_prices.csv`)
2. Processing:
   - Calculate daily returns
   - Compute moving averages
3. Output: Processed dataset (`output.csv`)

## Example Output
| date       | price | return  | ma_5   |
|------------|------|--------|--------|
| 2024-01-01 | 100  |        |        |
| 2024-01-02 | 102  | 0.02   |        |
| 2024-01-05 | 107  | 0.019  | 103.0  |

## Future Improvements
- Integrate real-time market data via API
- Support multiple stocks
- Add global identifers i.e. Ticker Symbols
- Add basic trading strategy logic
- Load data into SQL for analysis

## Author
Bryan White