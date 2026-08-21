from flask import Flask, jsonify, render_template
import sqlite3

app = Flask(__name__)

def get_db():
    conn = sqlite3.connect("app.db")
    conn.row_factory = sqlite3.Row
    return conn

@app.route("/")
def home():
    return render_template("index.html")

@app.route("/api/feed")
def feed():
    conn = get_db()
    videos = conn.execute("SELECT * FROM videos").fetchall()
    conn.close()
    return jsonify([dict(v) for v in videos])

@app.route("/api/view/<int:video_id>", methods=["POST"])
def view_video(video_id):
    conn = get_db()
    conn.execute("UPDATE videos SET views = views + 1, earnings = earnings + 0.005 WHERE id = ?", (video_id,))
    conn.commit()
    conn.close()
    return jsonify({"status": "success"})

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000, debug=True)
