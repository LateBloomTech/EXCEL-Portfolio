import os
import time
import json
import smtplib
from email.mime.application import MIMEApplication
from email.mime.multipart import MIMEMultipart
from email.mime.text import MIMEText

# --- 設定ファイルを読み込む ---
try:
    with open('config.json', 'r', encoding='utf-8') as f:
        config = json.load(f)
    SENDER_EMAIL = config['sender_email']
    APP_PASSWORD = config['app_password']
    RECEIVER_EMAIL = config['receiver_email'] # 送信先もconfigから読み込む

except FileNotFoundError:
    print("エラー: 設定ファイル 'config.json' が見つかりません。")
    input("何かキーを押すと終了します...")
    exit()
except KeyError as e:
    print(f"エラー: 設定ファイルに'{e.args[0]}'がありません。config.jsonを確認してください。")
    input("何かキーを押すと終了します...")
    exit()


# --- その他の設定 ---
# 監視するフォルダのパス
MONITOR_FOLDER = r'C:\Users\xxxxxx\Desktop\xxxxxx\xxxxxxFOLDER'

# メールの件名と本文
SUBJECT = '【自動通知】PDFファイル'
BODY = 'お疲れ様です。\nPDFファイルをお送りしますので、ご確認ください。'
# --- 設定ここまで ---

def send_email(recipient_email, attachment_path):
    """指定された宛先にPDFを添付してGmailからメールを送信する関数"""
    try:
        print(f" {recipient_email} 宛にメールを送信しています...")

        # メールの器を作成
        msg = MIMEMultipart()
        msg['Subject'] = SUBJECT
        msg['From'] = SENDER_EMAIL
        msg['To'] = recipient_email
        msg.attach(MIMEText(BODY, 'plain'))

        # PDFファイルを添付
        with open(attachment_path, "rb") as f:
            part = MIMEApplication(f.read(), Name=os.path.basename(attachment_path))
        part['Content-Disposition'] = f'attachment; filename="{os.path.basename(attachment_path)}"'
        msg.attach(part)

        # Gmailサーバーに接続してメールを送信
        with smtplib.SMTP_SSL('smtp.gmail.com', 465) as smtp:
            smtp.login(SENDER_EMAIL, APP_PASSWORD)
            smtp.send_message(msg)
        
        print(" 送信完了しました。")

    except Exception as e:
        print(f"エラー: メールの送信に失敗しました。詳細: {e}")

# --- メインの処理 ---
if __name__ == "__main__":
    print(f" フォルダの監視を開始しました: {MONITOR_FOLDER}")
    print(f"   (新しいPDFが追加されると、自動的に '{RECEIVER_EMAIL}' へ送信されます)")
    print("（このウィンドウは閉じずに、そのままにしておいてください）")

    processed_files = set(os.listdir(MONITOR_FOLDER))

    try:
        while True:
            current_files = set(os.listdir(MONITOR_FOLDER))
            new_files = current_files - processed_files
            
            if new_files:
                print("-" * 40)
                for filename in new_files:
                    if filename.lower().endswith('.pdf'):
                        print(f"新しいPDFを発見: {filename}")
                        full_path = os.path.join(MONITOR_FOLDER, filename)
                        
                        # configから読み込んだ宛先に自動で送信
                        send_email(RECEIVER_EMAIL, full_path)
                
                processed_files.update(new_files)
            
            time.sleep(5)
    except KeyboardInterrupt:
        print("\n 監視を終了しました。")