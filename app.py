from flask import Flask, request, render_template
import requests

app = Flask(__name__)

def get_full_postal(lat, lon):
    try:
        url = f"https://nominatim.openstreetmap.org/reverse?lat={lat}&lon={lon}&format=json"
        headers = {"User-Agent": "flask-app"}

        res = requests.get(url, headers=headers)
        data = res.json()

        return data.get("address", {}).get("postcode", "N/A")
    except:
        return "N/A"


def get_ip_details(ip):
    try:
        url = f"https://ipinfo.io/{ip}/json"
        data = requests.get(url).json()

        if "bogon" in data:
            return None

        loc = data.get("loc", "")
        lat, lon = loc.split(",") if loc else (None, None)

        lat = float(lat) if lat else None
        lon = float(lon) if lon else None

        postal = get_full_postal(lat, lon) if lat and lon else "N/A"

        return {
            "ip": ip,
            "postal": postal,
            "city": data.get("city", "N/A"),
            "region": data.get("region", "N/A"),
            "country": data.get("country", "N/A"),
            "lat": lat,
            "lon": lon
        }
    except:
        return None


@app.route('/', methods=['GET', 'POST'])
def index():
    result = None
    if request.method == 'POST':
        ip = request.form.get('ip')
        result = get_ip_details(ip)

    return render_template('index.html', result=result)


if __name__ == "__main__":
    app.run(host="0.0.0.0", port=10000)