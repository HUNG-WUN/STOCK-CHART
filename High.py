import pandas as pd

# 讀取Excel資料
def read_excel(file_path):
    try:
        data = pd.read_excel(file_path)
        print("成功讀取Excel檔案")
        return data
    except Exception as e:
        print(f"讀取Excel檔案時出錯: {e}")
        return None

# 顯示簡單資料以檢查格式
def display_data(data):
    if data is not None:
        print(data.head())
    else:
        print("無資料可顯示")

# 找出可能大漲的股票
def find_top_gaining_stocks(data):
    if data is not None:
        data.columns = data.columns.str.strip()
        if '三大法人買賣超股數' not in data.columns:
            print("資料中找不到 '三大法人買賣超股數' 欄位")
            return None
        data['三大法人買賣超股數'] = pd.to_numeric(data['三大法人買賣超股數'], errors='coerce')
        sorted_data = data.sort_values(by='三大法人買賣超股數', ascending=False)
        return sorted_data.head(10)
    else:
        print("無資料進行分析")
        return None

# 找出可能大跌的股票
def find_top_losing_stocks(data):
    if data is not None:
        data.columns = data.columns.str.strip()
        if '三大法人買賣超股數' not in data.columns:
            print("資料中找不到 '三大法人買賣超股數' 欄位")
            return None
        data['三大法人買賣超股數'] = pd.to_numeric(data['三大法人買賣超股數'], errors='coerce')
        sorted_data = data.sort_values(by='三大法人買賣超股數', ascending=True)  # 由小到大排序
        return sorted_data.head(10)
    else:
        print("無資料進行分析")
        return None

# 讀取Excel檔案
excel_path = 'T86_ALL_20250311.xlsx'  # 請更改為您的Excel檔案路徑
data = read_excel(excel_path)
display_data(data)

# 找出可能大漲的股票
top_gaining_stocks = find_top_gaining_stocks(data)
if top_gaining_stocks is not None:
    print("可能大漲的股票:")
    print(top_gaining_stocks[['證券代號', '證券名稱', '三大法人買賣超股數']])

# 找出可能大跌的股票
top_losing_stocks = find_top_losing_stocks(data)
if top_losing_stocks is not None:
    print("可能大跌的股票:")
    print(top_losing_stocks[['證券代號', '證券名稱', '三大法人買賣超股數']])
