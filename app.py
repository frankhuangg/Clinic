from flask import Flask, request, abort
from linebot import LineBotApi, WebhookHandler
from linebot.exceptions import InvalidSignatureError
from linebot.models import MessageEvent, TextMessage, TextSendMessage

# 引入自訂的 AI 模組
from modules.disease_prediction.model import predict_disease
from modules.trend_analysis.trends import get_medical_trends

app = Flask(__name__)

# 請在環境變數或 config.py 中設定你的金鑰
LINE_CHANNEL_ACCESS_TOKEN = 'YOUR_CHANNEL_ACCESS_TOKEN'
LINE_CHANNEL_SECRET = 'YOUR_CHANNEL_SECRET'

line_bot_api = LineBotApi(LINE_CHANNEL_ACCESS_TOKEN)
handler = WebhookHandler(LINE_CHANNEL_SECRET)

@app.route("/callback", methods=['POST'])
def callback():
    signature = request.headers['X-Line-Signature']
    body = request.get_data(as_text=True)
    try:
        handler.handle(body, signature)
    except InvalidSignatureError:
        abort(400)
    return 'OK'

@handler.add(MessageEvent, message=TextMessage)
def handle_message(event):
    user_msg = event.message.text
    
    # 簡單的關鍵字路由範例
    if "預測" in user_msg:
        # 假設使用者輸入症狀，這裡呼叫你的模型
        symptoms = user_msg.replace("預測", "").strip()
        result = predict_disease(symptoms)
        reply = f"根據您的症狀，預測結果可能為：{result}"
    
    elif "趨勢" in user_msg:
        trends = get_medical_trends()
        reply = f"近期的醫療搜尋趨勢：\n{trends}"
    
    else:
        reply = "歡迎使用智慧診所！請輸入「預測 [症狀]」或「趨勢」來使用服務。"

    line_bot_api.reply_message(event.reply_token, TextSendMessage(text=reply))

if __name__ == "__main__":
    app.run(port=5000, debug=True)