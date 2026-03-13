from flask import Flask, request, jsonify, render_template, redirect, url_for
import json
import os
from pymongo.errors import PyMongoError
from dotenv import load_dotenv

load_dotenv()

DATA_FILE = os.path.join(os.path.dirname(__file__), 'data.json')

app = Flask(__name__)

# flask home page
@app.route('/')
def home():
    return '<h1 style="text-align:center;">Welcome to the Flask API</h1>', 200

# post data to check print in console
@app.route('/api', methods=['POST'])
def receive_data():
    data = request.get_json()
    print(data)
    return jsonify({"message": "Data received successfully", "received_data": data}), 200

#creating get data from local json file
@app.route('/api', methods=['GET'])
def get_data():
    try:
        with open(DATA_FILE, 'r') as f:
            data = json.load(f)
        return jsonify(data)
    except FileNotFoundError:
        return jsonify({"error": "Data file not found"}), 404
    except json.JSONDecodeError:
        return jsonify({"error": "Invalid data format"}), 500

if __name__ == '__main__':
    app.run(debug=True)