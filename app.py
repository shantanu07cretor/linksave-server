from flask import Flask, request, jsonify
import yt_dlp

app = Flask(__name__)

@app.route("/")
def home():
    return "LinkSave server running"

@app.route("/get")
def get():
    url = request.args.get("url", "")
    if not url:
        return jsonify(error="no url"), 400
    opts = {"format": "best[ext=mp4]/best", "quiet": True}
    try:
        with yt_dlp.YoutubeDL(opts) as ydl:
            info = ydl.extract_info(url, download=False)
        return jsonify(title=info.get("title"), link=info.get("url"))
    except Exception as e:
        return jsonify(error=str(e)), 500
