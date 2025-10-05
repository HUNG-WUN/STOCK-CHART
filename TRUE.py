import yfinance as yf
import pandas as pd
from sklearn.linear_model import LinearRegression
import numpy as np

# 假設這些是我們的股票代號
stock_ids = ['2027.TW']


# 定義一個函數來抓取並計算基本面指標
def get_stock_data(stock_id):
    stock = yf.Ticker(stock_id)

    # 抓取股價資料
    info = stock.info
    current_price = info.get('currentPrice', None)  # 當前股價
    pe_ratio = info.get('trailingPE', None)  # 本益比（P/E ratio）

    # 假設盈餘預測（ESP）是預測每股盈餘的部分
    # 這個數據可能需要透過其它來源來獲取，這裡以虛擬數據示範
    esp = info.get('earningsQuarterlyGrowth', None) * 100  # 這個通常是增長率，但假設我們以此為ESP

    return {
        'stock_id': stock_id,
        'current_price': current_price,
        'PE': pe_ratio,
        'ESP': esp
    }


# 收集所有股票的資料
stocks_data = []
for stock_id in stock_ids:
    data = get_stock_data(stock_id)
    stocks_data.append(data)

# 將資料轉換為 DataFrame
df = pd.DataFrame(stocks_data)

# 移除缺失的資料
df = df.dropna()

# 特徵變數（ESP 和 P.E.）
X = df[['ESP', 'PE']]

# 目標變數（股價）
y = df['current_price']

# 建立回歸模型
model = LinearRegression()

# 訓練模型
model.fit(X, y)

# 使用訓練好的模型預測股價
df['predicted_price'] = model.predict(X)

# 顯示結果
print(df[['stock_id', 'ESP', 'PE', 'current_price', 'predicted_price']])
