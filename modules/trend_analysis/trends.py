from pytrends.request import TrendReq
import pandas as pd

def get_medical_trends():
    # 初始化 Pytrends (設定為台灣時區)
    pytrends = TrendReq(hl='zh-TW', tz=-480)
    
    # 設定要查詢的醫療關鍵字
    kw_list = ["醫療", "疫情", "口罩"]
    
    # 建立 Payload，時間範圍設定為近期
    pytrends.build_payload(kw_list, cat=0, timeframe='today 1-m', geo='TW')
    
    # 取得搜尋趨勢 DataFrame
    interest_over_time_df = pytrends.interest_over_time()
    
    if not interest_over_time_df.empty:
        # 取得最新一天的趨勢分數
        latest_data = interest_over_time_df.iloc[-1]
        trend_msg = (
            f"關鍵字【醫療】熱度: {latest_data['醫療']}\n"
            f"關鍵字【疫情】熱度: {latest_data['疫情']}\n"
            f"關鍵字【口罩】熱度: {latest_data['口罩']}"
        )
        return trend_msg
    else:
        return "目前無法取得趨勢資料。"