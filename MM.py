import pandas as pd

# 讀取 Excel 資料
def read_excel(file_path):
    try:
        data = pd.read_excel(file_path, engine='openpyxl')  # 指定 openpyxl 避免錯誤
        print(f"✅ 成功讀取 {file_path}")
        return data
    except Exception as e:
        print(f"❌ 讀取 {file_path} 失敗: {e}")
        return None

# 顯示前幾行數據（確認格式）
def display_data(data):
    if data is not None:
        print(data.head())
    else:
        print("⚠️ 無資料可顯示")

# 找出法人買賣超前 10 名的股票
def find_top_gaining_stocks(data):
    if data is None:
        print("⚠️ 無資料可分析")
        return None

    # 重新命名欄位，避免不必要的空白
    data.columns = data.columns.str.strip()

    # 確保必要欄位存在
    required_columns = {'證券代號', '證券名稱', '三大法人買賣超股數'}
    if not required_columns.issubset(data.columns):
        print(f"⚠️ 缺少必要欄位: {required_columns - set(data.columns)}")
        return None

    # 轉換數值型態，處理 NaN
    data['三大法人買賣超股數'] = pd.to_numeric(data['三大法人買賣超股數'], errors='coerce').fillna(0)

    # 根據法人買賣超排序
    sorted_data = data.sort_values(by='三大法人買賣超股數', ascending=False)

    # 取前 10 名
    top_gaining_stocks = sorted_data.head(10)
    return top_gaining_stocks

# 預測法人趨勢（做多 or 做空）
def predict_market_trend(data):
    if data is None:
        print("⚠️ 無法預測，資料為空")
        return None

    # 確保必要欄位存在
    required_columns = {'證券代號', '證券名稱', '三大法人買賣超股數'}
    if not required_columns.issubset(data.columns):
        print(f"⚠️ 缺少必要欄位: {required_columns - set(data.columns)}")
        return None

    # 計算法人買賣超總和
    total_net_buy = data['三大法人買賣超股數'].sum()

    # 判斷方向
    if total_net_buy > 0:
        print("📈 法人近期偏多（可能做多）")
        return "多頭"
    elif total_net_buy < 0:
        print("📉 法人近期偏空（可能做空）")
        return "空頭"
    else:
        print("🔍 法人無明顯方向（震盪）")
        return "震盪"

# ========== 主要程式執行區域 ==========
# 指定 Excel 檔案路徑
excel_path_1 = 'T86_ALL_20250211.xlsx'  # 第一個 Excel 檔案
excel_path_2 = 'TWT54U_ALL_20250203.xlsx'  # 第二個 Excel 檔案

# 讀取兩個 Excel 檔案
data_1 = read_excel(excel_path_1)
data_2 = read_excel(excel_path_2)

# 合併兩個資料表
if data_1 is not None and data_2 is not None:
    combined_data = pd.concat([data_1, data_2], ignore_index=True)
    print("✅ 資料合併完成")
else:
    combined_data = None

# 顯示合併後的數據
display_data(combined_data)

# 找出買超前 10 名的股票
top_gaining_stocks = find_top_gaining_stocks(combined_data)
if top_gaining_stocks is not None:
    print("\n📌 **可能大漲的股票**\n")
    print(f"{'證券代號':<12} {'證券名稱':<15} {'三大法人買賣超股數':>15}")
    for _, row in top_gaining_stocks.iterrows():
        print(f"{row['證券代號']:<12} {row['證券名稱']:<15} {row['三大法人買賣超股數']:>15,.0f}")

# 預測法人趨勢
market_trend = predict_market_trend(combined_data)
print("\n🔍 **預測法人操作方向:**", market_trend)
