from flask import Flask, request, jsonify, render_template, redirect, url_for
import json
import os
from pymongo import MongoClient
from pymongo.errors import PyMongoError
from dotenv import load_dotenv

load_dotenv()

DATA_FILE = os.path.join(os.path.dirname(__file__), 'data.json')

app = Flask(__name__)

# MongoDB connection setup
MONGO_URI = os.getenv('MONGO_URI')
client = MongoClient(MONGO_URI)
db = client['tutedude_db']
collection = db['submissions']

# flask home page
@app.route('/')
def home():
    return '<h1 style="text-align:center;">Welcome to the Flask API</h1>', 200

# accepting name and description frontend and store in the mongodb submissions table
@app.route('/submittodoitem', methods=['POST'])
def submit_todo_item():
    name = request.form.get('name')
    description = request.form.get('description')

    if not name or not description:
        return render_template('form.html', error="Both name and description are required."), 400

    todo_item = {
        "name": name,
        "description": description
    }

    try:
        collection.insert_one(todo_item)
        return redirect(url_for('success'))
    except PyMongoError as e:
        return render_template('form.html', error="Database error:" + str(e)), 500
    except Exception as e:
        return render_template('form.html', error='An unexpected error occurred: ' + str(e)), 500

@app.route('/success')
def success():
    return '<h1 style="text-align:center;">Todo item submitted successfully!</h1>', 200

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