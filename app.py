import os, secrets, hashlib
from flask import Flask, render_template, request, jsonify, session

app = Flask(__name__)
app.secret_key = os.environ.get("SESSION_SECRET", secrets.token_hex(32))
FLAG = os.environ.get("CTF_FLAG", "cookies{set_a_private_flag_on_render}")

# The evidence is intentionally split across separate in-world artefacts.
# Do not put the real flag in HTML, JavaScript, comments, or public assets.
BROADCASTS = [
    {"time": "05:40", "channel": "OVEN-1", "caption": "The first bell is a decoy. Keep the frame that arrives after the flour song."},
    {"time": "05:55", "channel": "OVEN-2", "caption": "A good batch is never read left-to-right. The old baker starts at the cooling rack."},
    {"time": "06:10", "channel": "OVEN-3", "caption": "When the red lamp is on, trust the third tray; when it is dark, trust the first."},
    {"time": "06:25", "channel": "OVEN-1", "caption": "Today's special: cardamom, cocoa, vanilla, sesame. The menu order is not the serving order."},
    {"time": "06:40", "channel": "OVEN-2", "caption": "The wall clock runs seven minutes fast. The broadcast clock does not."},
    {"time": "06:55", "channel": "OVEN-3", "caption": "A missing biscuit leaves a blank space. Do not fill it with the next letter."},
]
MENU = [
    {"tray": "A", "item": "Cardamom swirl", "shelf": "3", "note": "Aroma reaches the TV before the bell."},
    {"tray": "B", "item": "Cocoa knot", "shelf": "1", "note": "The darkest tray is not always the last."},
    {"tray": "C", "item": "Vanilla moon", "shelf": "4", "note": "The moon is served opposite the sun."},
    {"tray": "D", "item": "Sesame ring", "shelf": "2", "note": "Count shelves from the cooling rack, not the door."},
]
SERVICE_LOG = [
    {"stamp": "05:48", "event": "Flour mixer started", "lamp": "OFF"},
    {"stamp": "06:03", "event": "Red oven lamp test", "lamp": "ON"},
    {"stamp": "06:17", "event": "Cooling rack rotated", "lamp": "ON"},
    {"stamp": "06:31", "event": "Power dip; one tray not recorded", "lamp": "OFF"},
    {"stamp": "06:44", "event": "Wall clock corrected", "lamp": "OFF"},
]
RECEIPTS = [
    {"ticket": "184", "time": "06:12", "tray": "C", "mark": "7"},
    {"ticket": "185", "time": "06:24", "tray": "A", "mark": "2"},
    {"ticket": "186", "time": "06:36", "tray": "D", "mark": "9"},
    {"ticket": "187", "time": "06:48", "tray": "B", "mark": "4"},
]

@app.route("/")
def index():
    # A per-visit nonce makes every browser session distinct without revealing the flag.
    if "visitor" not in session:
        session["visitor"] = secrets.token_hex(4)
    return render_template("index.html", visitor=session["visitor"])

@app.route("/broadcast")
def broadcast():
    return render_template("broadcast.html", rows=BROADCASTS)

@app.route("/menu")
def menu():
    return render_template("menu.html", rows=MENU)

@app.route("/maintenance")
def maintenance():
    return render_template("maintenance.html", rows=SERVICE_LOG)

@app.route("/receipts")
def receipts():
    return render_template("receipts.html", rows=RECEIPTS)

@app.route("/signal-check", methods=["POST"])
def signal_check():
    submitted = request.form.get("flag", "").strip()
    if secrets.compare_digest(submitted, FLAG):
        return jsonify({"ok": True, "message": "SIGNAL RESTORED. The bakery TV is finally in sync."})
    return jsonify({"ok": False, "message": "Static. That combination does not unlock the broadcast."}), 403

@app.errorhandler(404)
def not_found(_):
    return render_template("404.html"), 404

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=int(os.environ.get("PORT", 5000)))
