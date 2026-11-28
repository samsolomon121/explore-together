
import os
import hmac
from flask import Flask, request, jsonify, render_template, Response

app = Flask(__name__)

GPS_PASSWORD = os.environ.get("GPS_PASSWORD")

latest_location = {
    "latitude": None,
    "longitude": None
}


@app.before_request
def protect_app():
    auth = request.authorization

    if not GPS_PASSWORD:
        return "Server password is not configured.", 503

    if (
        not auth
        or auth.username != "gpsuser"
        or not hmac.compare_digest(auth.password or "", GPS_PASSWORD)
    ):
        return Response(
            "Authentication required",
            401,
            {"WWW-Authenticate": 'Basic realm="GPS Tracker"'}
        )


@app.route("/")
def home():
    return render_template("index.html")


@app.route("/location", methods=["POST"])
def receive_location():
    global latest_location

    data = request.get_json(silent=True)

    if not isinstance(data, dict):
        return jsonify({"error": "Invalid location data"}), 400

    latitude = data.get("latitude")
    longitude = data.get("longitude")

    if not isinstance(latitude, (int, float)) or not isinstance(longitude, (int, float)):
        return jsonify({"error": "Invalid coordinates"}), 400

    if not (-90 <= latitude <= 90 and -180 <= longitude <= 180):
        return jsonify({"error": "Coordinates out of range"}), 400

    latest_location["latitude"] = latitude
    latest_location["longitude"] = longitude

    return jsonify({"status": "Location received"})


@app.route("/get-location")
def get_location():
    return jsonify(latest_location)


if __name__ == "__main__":
    app.run(host="127.0.0.1", port=5000, debug=False)
