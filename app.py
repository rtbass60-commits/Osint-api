import requests
from flask import Flask, request, jsonify

app = Flask(__name__)

# Base URLs of original APIs
MOBILE_API = "https://blackhatfrozen.store/lodalelobaby/api.php?key=FROZEN&type=mobile&term="
AADHAR_API = "https://blackhatfrozen.store/lodalelobaby/api.php?key=FROZEN&type=id_number&term="

@app.route("/", methods=["GET"])
def home():
    return jsonify({
        "message": "Welcome to NumToInfo API 🚀",
        "usage": {
            "mobile_lookup": "/get?num=9876543210",
            "aadhar_lookup": "/get?aadhar=123456789123"
        },
        "owner": "@IAmMrWeirdo"
    })

@app.route("/get", methods=["GET"])
def get_data():
    num = request.args.get("num")
    aadhar = request.args.get("aadhar")

    if num:
        url = MOBILE_API + num
    elif aadhar:
        url = AADHAR_API + aadhar
    else:
        return jsonify({
            "error": "Missing parameter.",
            "usage": {
                "mobile_lookup": "/get?num=9876543210",
                "aadhar_lookup": "/get?aadhar=123456789123"
            },
            "owner": "@IAmMrWeirdo"
        }), 400

    try:
        response = requests.get(url, timeout=10)
        data = response.json()
    except Exception as e:
        return jsonify({"error": "Failed to fetch from original API", "details": str(e)}), 500

    # Add owner field
    if isinstance(data, dict):
        data["owner"] = "@IAmMrWeirdo"
    elif isinstance(data, list):
        for obj in data:
            if isinstance(obj, dict):
                obj["owner"] = "@IAmMrWeirdo"

    return jsonify(data)


if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000)