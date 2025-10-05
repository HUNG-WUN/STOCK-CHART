import pandas as pd


# 讀取Excel資料
def read_excel(file_path):
    try:
        # 使用 pd.read_excel 來讀取 Excel 文件，確保安裝了 openpyxl
        data = pd.read_excel(file_path)
        print(f"成功讀取 {file_path} 檔案")
        return data
    except Exception as e:
        print(f"讀取 {file_path} 檔案時出錯: {e}")
        return None


# 顯示簡單資料以檢查格式
def display_data(data):
    if data is not None:
        print(data.head())  # 顯示資料的前幾行以檢查
    else:
        print("無資料可顯示")


# 根據法人買賣超數據排序，找出可能大漲的股票
def find_top_gaining_stocks(data):
    if data is not None:
        # 清理欄位名稱，去除可能的多餘空白
        data.columns = data.columns.str.strip()

        # 檢查是否有 '三大法人買賣超股數' 欄位
        if '三大法人買賣超股數' not in data.columns:
            print("資料中找不到 '三大法人買賣超股數' 欄位")
            return None

        # 轉換 '三大法人買賣超股數' 為數值型態
        data['三大法人買賣超股數'] = pd.to_numeric(data['三大法人買賣超股數'], errors='coerce')

        # 按照 '三大法人買賣超股數' 排序，找出最活躍的股票
        sorted_data = data.sort_values(by='三大法人買賣超股數', ascending=False)

        # 顯示買賣超股數最多的前10只股票
        top_gaining_stocks = sorted_data.head(10)
        return top_gaining_stocks
    else:
        print("無資料進行分析")
        return None


# 讀取兩個Excel檔案並合併
excel_path_1 = 'T86_ALL_20250311.xlsx'  # 第一個 Excel 檔案
excel_path_2 = 'TWT54U_ALL_20250310.xlsx'  # 第二個 Excel 檔案

# 讀取兩個檔案
data_1 = read_excel(excel_path_1)
data_2 = read_excel(excel_path_2)

# 合併資料，假設兩個檔案的格式一致，且需要按行合併
if data_1 is not None and data_2 is not None:
    combined_data = pd.concat([data_1, data_2], ignore_index=True)
    print("資料合併完成")
else:
    combined_data = None

# 顯示合併後的資料
display_data(combined_data)

# 找出可能大漲的股票
top_gaining_stocks = find_top_gaining_stocks(combined_data)
if top_gaining_stocks is not None:
    print("可能大漲的股票:")

    # 顯示資料並進行手動格式化
    print("{:<12}  {:<15}  {:10}".format("證券代號", "證券名稱", "三大法人買賣超股數"))

    # 手動格式化每一列，保證寬度一致，並從第三位對齊數值
    for index, row in top_gaining_stocks[['證券代號', '證券名稱', '三大法人買賣超股數']].iterrows():
        print("{:<12}  {:<15}  {:10}".format(  # 使用 `>` 來確保數值右對齊
            str(row['證券代號']).ljust(12),  # 證券代號靠左對齊
            str(row['證券名稱']).ljust(12),  # 證券名稱靠左對齊
            str(row['三大法人買賣超股數'])
        ))
