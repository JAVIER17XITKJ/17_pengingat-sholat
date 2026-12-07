from flask import Flask, render_template, jsonify
import requests

app = Flask(__name__)

NAMA_KOTA = "Kediri"
NEGARA = "Indonesia"
METODE = 20  # Standar Kemenag RI

@app.route("/")
def index():
    return render_template("index.html", kota=NAMA_KOTA)

@app.route("/api/jadwal")
def get_jadwal():
    url = f"http://api.aladhan.com/v1/timingsByCity?city={NAMA_KOTA}&country={NEGARA}&method={METODE}"
    try:
        response = requests.get(url)
        data = response.json()
        if data["code"] == 200:
            timings = data["data"]["timings"]
            return jsonify({
                "status": "sukses",
                "jadwal": {
                    "Subuh": timings.get("Fajr"),
                    "Dzuhur": timings.get("Dhuhr"),
                    "Ashar": timings.get("Asr"),
                    "Maghrib": timings.get("Maghrib"),
                    "Isya": timings.get("Isha")
                }
            })
    except Exception as e:
        pass
    return jsonify({"status": "gagal"})

if __name__ == "__main__":
    app.run(debug=True)