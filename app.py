
from flask import Flask, render_template, request, send_file, flash, redirect, url_for
import yt_dlp
import os
import uuid

app = Flask(__name__)
app.secret_key = "omar-secret-key"

DOWNLOAD_FOLDER = "downloads"
if not os.path.exists(DOWNLOAD_FOLDER):
    os.makedirs(DOWNLOAD_FOLDER)

@app.route('/')
def welcome():
    return render_template("welcome.html")

@app.route('/home')
def index():
    return render_template("index.html")

@app.route('/download', methods=['POST'])
def download():
    url = request.form.get('url', '').strip()
    source = request.form.get('source', 'unknown').strip().lower()

    if not url:
        flash("⚠️ من فضلك أدخل رابط صحيح")
        return redirect(url_for("index"))

    filename = os.path.join(DOWNLOAD_FOLDER, f"{uuid.uuid4()}.mp4")

    ydl_opts = {
        'outtmpl': filename,
        'format': 'bestvideo+bestaudio/best',
        'merge_output_format': 'mp4',
        'noplaylist': True,
        'quiet': True
    }

    try:
        with yt_dlp.YoutubeDL(ydl_opts) as ydl:
            ydl.download([url])

        response = send_file(filename, as_attachment=True)
        try:
            os.remove(filename)
        except:
            pass
        return response

    except Exception as e:
        flash("❌ حدث خطأ أثناء التحميل — تأكد أن الرابط مباشر ومتاح للتحميل")
        try:
            if os.path.exists(filename):
                os.remove(filename)
        except:
            pass
        return redirect(url_for("index"))

if __name__ == '__main__':
    port = int(os.environ.get("PORT", 5000))
    app.run(debug=True, host="0.0.0.0", port=port)
