import os
import requests
import yfinance as yf
import pandas as pd
from datetime import datetime

# 已經直接替換成你圖片中的 Telegram Token
TELEGRAM_TOKEN = 'AIzaSyD2Zws6zjqxf0EuMDGP1wY95fce9B0p4ZA'

# Chat ID 目前仍維持從 GitHub Secrets 讀取 (或者你拿到後也可以直接像上面一樣用單引號包起來貼上)
TELEGRAM_CHAT_ID = os.environ.get('TELEGRAM_CHAT_ID')

# 設定要追蹤的 ETF 標的 (台股需加上 .TW 上市 或 .TWO 上櫃)
etf_list = ['00937B.TWO', '00878.TW', '00992A.TW']

def get_etf_data(tickers):
    report = "📊 【War God 每日 ETF 報價】\n"
    report += f"📅 日期：{datetime.now().strftime('%Y-%m-%d')}\n\n"
    
    for ticker in tickers:
        try:
            stock = yf.Ticker(ticker)
            # 取得最近一天的歷史資料
            hist = stock.history(period="1d")
            if not hist.empty:
                close_price = hist['Close'].iloc[-1]
                # 把字尾的 .TW 或 .TWO 拿掉讓版面更乾淨
                clean_name = ticker.replace('.TW', '').replace('.TWO', '')
                report += f"🔹 {clean_name}: {close_price:.2f} 元\n"
            else:
                report += f"🔹 {ticker}: 今日無交易資料\n"
        except Exception as e:
            report += f"🔹 {ticker}: 讀取錯誤\n"
            
    return report

def send_telegram_message(message):
    url = f"https://api.telegram.org/bot{TELEGRAM_TOKEN}/sendMessage"
    payload = {
        "chat_id": TELEGRAM_CHAT_ID,
        "text": message
    }
    response = requests.post(url, json=payload)
    if response.status_code == 200:
        print("✅ Telegram 訊息發送成功！")
    else:
        print(f"❌ 發送失敗：{response.text}")

if __name__ == "__main__":
    # 1. 抓取報價組合訊息
    msg = get_etf_data(etf_list)
    print(msg) # 在 GitHub Actions 後台印出方便除錯
    
    # 2. 發送到 Telegram
    if TELEGRAM_TOKEN and TELEGRAM_CHAT_ID:
        send_telegram_message(msg)
    else:
        print("⚠️ 找不到 Telegram 金鑰或 Chat ID，請檢查設定！")
