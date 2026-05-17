from flask import Flask, jsonify, request
import json
import os
from threading import Thread

app = Flask(__name__)

# Configuration
DB_PARTS = ["data_part1.json", "data_part2.json"]
API_KEY = "diwazz"

# Global variable to store the indexed database
indexed_db = {}
is_loading = False

def validate_nepali_number(number: str):
    if not number.isdigit() or len(number) != 10:
        return False
    prefix = number[:3]
    valid_prefixes = ["984", "985", "986", "974", "975", "976", "972", "980", "981", "982", "961", "962", "988"]
    return prefix in valid_prefixes

def load_and_index_db():
    global indexed_db, is_loading
    is_loading = True
    print("Starting to index multi-part database...")
    try:
        new_index = {}
        for part in DB_PARTS:
            if os.path.exists(part):
                print(f"Loading {part}...")
                with open(part, "r") as f:
                    data = json.load(f)
                
                for entry in data:
                    mobile = entry.get("mobile")
                    if mobile:
                        if mobile not in new_index:
                            new_index[mobile] = []
                        new_index[mobile].append(entry)
            else:
                print(f"Database part {part} not found.")
        
        indexed_db = new_index
        print(f"Database indexed successfully. Total unique numbers: {len(indexed_db)}")
    except Exception as e:
        print(f"Error during indexing: {e}")
    finally:
        is_loading = False

# Load database on startup
Thread(target=load_and_index_db).start()

@app.route('/')
def home():
    status = "Loading..." if is_loading else "Ready"
    return jsonify({
        "message": "Nepali Advanced Info API is running",
        "db_status": status,
        "total_numbers": len(indexed_db)
    })

@app.route('/api/key=<key>/num=<number>')
def get_info(key, number):
    if key != API_KEY:
        return jsonify({"success": False, "message": "Invalid API Key"}), 403
    
    if not validate_nepali_number(number):
        return jsonify({
            "success": False, 
            "message": "Invalid Only Number for Nepali",
            "number": number
        }), 400
    
    if is_loading and not indexed_db:
        return jsonify({"success": False, "message": "Database is still loading..."}), 503

    results = indexed_db.get(number)
    
    if results:
        return jsonify({
            "success": True,
            "data": results,
            "count": len(results)
        })
    else:
        return jsonify({
            "success": False,
            "message": "Number not found in database",
            "number": number
        }), 404

if __name__ == '__main__':
    port = int(os.environ.get("PORT", 5000))
    app.run(host='0.0.0.0', port=port)
