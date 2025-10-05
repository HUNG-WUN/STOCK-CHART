import pandas as pd
import numpy as np
from sklearn.ensemble import RandomForestRegressor
from sklearn.model_selection import train_test_split
from sklearn.metrics import mean_absolute_error, mean_squared_error
from yahoo_fin import stock_info as si

# 下載股價資料
def fetch_stock_data(stock_code):
    data = si.get_data(stock_code)
    return data

# 技術指標計算：移動平均線、RSI、MACD等
def compute_technical_indicators(data):
    # 移動平均線
    data['Map5'] = data['close'].rolling(window=5).mean()
    data['Map10'] = data['close'].rolling(window=10).mean()
    data['Map20'] = data['close'].rolling(window=20).mean()

    # RSI 計算
    delta = data['close'].diff()
    gain = (delta.where(delta > 0, 0)).rolling(window=14).mean()
    loss = (-delta.where(delta < 0, 0)).rolling(window=14).mean()
    rs = gain / loss
    data['RSI'] = 100 - (100 / (1 + rs))

    # MACD 計算
    data['EMA12'] = data['close'].ewm(span=12, adjust=False).mean()
    data['EMA26'] = data['close'].ewm(span=26, adjust=False).mean()
    data['MACD'] = data['EMA12'] - data['EMA26']
    data['MACD_signal'] = data['MACD'].ewm(span=9, adjust=False).mean()

    return data

# 預測股價
def predict_stock_price(data):
    # 處理數據
    data = compute_technical_indicators(data)
    data = data.dropna()  # 去除缺失值

    # 特徵與目標
    features = ['Map5', 'Map10', 'Map20', 'RSI', 'MACD', 'MACD_signal']
    X = data[features]
    y = data['close']

    # 訓練測試集劃分
    X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.2, random_state=42)

    # 隨機森林回歸模型
    model = RandomForestRegressor(n_estimators=100, random_state=42)
    model.fit(X_train, y_train)

    # 預測
    y_pred = model.predict(X_test)

    # 計算評估指標
    mae = mean_absolute_error(y_test, y_pred)
    mse = mean_squared_error(y_test, y_pred)
    print(f"MAE: {mae}, MSE: {mse}")

    return model.predict([X.iloc[-1]])[0]  # 預測下個交易日股價

# 下載資料並進行預測
stock_code = '2330.TW'  # 以台積電為例
data = fetch_stock_data(stock_code)
predicted_price = predict_stock_price(data)
print(f"Predicted closing price of {stock_code} for tomorrow: {predicted_price}")
stock_code = '3711.TW'  # 以台積電為例
data = fetch_stock_data(stock_code)
predicted_price = predict_stock_price(data)
print(f"Predicted closing price of {stock_code} for tomorrow: {predicted_price}")
stock_code = '2027.TW'  # 以台積電為例
data = fetch_stock_data(stock_code)
predicted_price = predict_stock_price(data)
print(f"Predicted closing price of {stock_code} for tomorrow: {predicted_price}")