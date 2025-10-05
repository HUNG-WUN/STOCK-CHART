import pandas as pd
import yfinance as yf
import numpy as np
from ta.momentum import RSIIndicator
from ta.trend import MACD
from ta.volatility import BollingerBands
from xgboost import XGBRegressor
from sklearn.model_selection import train_test_split
from sklearn.metrics import mean_squared_error


# 讀取 Excel 檔案
def load_data(file_path):
    df = pd.read_excel(file_path)
    df = df.rename(columns=lambda x: x.strip())  # 移除空白
    df["證券代號"] = df["證券代號"].astype(str).str.zfill(4) + ".TW"  # 確保代號格式正確
    return df


# 下載股價數據
def fetch_stock_data(tickers, start="2024-01-01", end="2025-12-31"):
    data = yf.download(tickers, start=start, end=end)
    print(data.columns)  # 檢查資料的欄位名稱
    return data["Adj Close"].reset_index()


# 計算技術指標
def compute_indicators(df):
    df["MA5"] = df["Adj Close"].rolling(window=5).mean()
    df["MA10"] = df["Adj Close"].rolling(window=10).mean()
    df["RSI"] = RSIIndicator(df["Adj Close"], window=14).rsi()
    macd = MACD(df["Adj Close"])
    df["MACD"] = macd.macd()
    df["Signal"] = macd.macd_signal()
    return df


# 合併法人數據與股價數據
def merge_data(stock_df, legal_df):
    stock_df["Date"] = pd.to_datetime(stock_df["Date"])
    legal_df["Date"] = pd.to_datetime(legal_df["Date"])
    return pd.merge(stock_df, legal_df, on=["Date", "證券代號"], how="left")


# 計算隔日漲跌幅（%）
def compute_target(df):
    df["Target"] = df.groupby("證券代號")["Adj Close"].pct_change().shift(-1) * 100
    return df


# 訓練 XGBoost 回歸模型
def train_xgboost(df):
    df = df.dropna()
    features = ["MA5", "MA10", "RSI", "MACD", "Signal", "三大法人買賣超股數"]  # 主要特徵
    X = df[features]
    y = df["Target"]

    X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.2, random_state=42)

    model = XGBRegressor(n_estimators=100, learning_rate=0.1, max_depth=5)
    model.fit(X_train, y_train)

    preds = model.predict(X_test)
    rmse = np.sqrt(mean_squared_error(y_test, preds))
    print(f"XGBoost RMSE: {rmse}")

    return model


# 主程式執行
if __name__ == "__main__":
    # 讀取 Excel 資料
    legal_data = load_data("T86_ALL_20250207.xlsx")  # 你的法人數據
    tickers = legal_data["證券代號"].unique().tolist()

    # 下載股價數據
    stock_data = fetch_stock_data(tickers)

    # 計算技術指標
    stock_data = compute_indicators(stock_data)

    # 合併數據
    merged_data = merge_data(stock_data, legal_data)

    # 計算隔日漲跌幅
    final_data = compute_target(merged_data)

    # 訓練 XGBoost 模型
    model = train_xgboost(final_data)
