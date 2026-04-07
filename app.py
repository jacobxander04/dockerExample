from flask import Flask, jsonify, request, send_from_directory
import os
from datetime import datetime, timedelta
import random

app = Flask(__name__, static_folder='static', static_url_path='')

# Mock tracking database
TRACKING_DATA = {
    "TRK001234567": {
        "status": "In Transit",
        "origin": "New York, NY",
        "destination": "Los Angeles, CA",
        "current_location": "Chicago, IL",
        "estimated_delivery": (datetime.now() + timedelta(days=2)).isoformat(),
        "created_at": (datetime.now() - timedelta(days=1)).isoformat(),
        "events": [
            {"timestamp": (datetime.now() - timedelta(days=1)).isoformat(), "location": "New York, NY", "status": "Picked up"},
            {"timestamp": (datetime.now() - timedelta(hours=12)).isoformat(), "location": "Philadelphia, PA", "status": "In transit"},
            {"timestamp": (datetime.now() - timedelta(hours=6)).isoformat(), "location": "Chicago, IL", "status": "At distribution center"},
        ]
    },
    "TRK009876543": {
        "status": "Delivered",
        "origin": "Seattle, WA",
        "destination": "Portland, OR",
        "current_location": "Portland, OR",
        "estimated_delivery": (datetime.now() - timedelta(days=1)).isoformat(),
        "created_at": (datetime.now() - timedelta(days=3)).isoformat(),
        "events": [
            {"timestamp": (datetime.now() - timedelta(days=3)).isoformat(), "location": "Seattle, WA", "status": "Picked up"},
            {"timestamp": (datetime.now() - timedelta(days=2)).isoformat(), "location": "Eugene, OR", "status": "In transit"},
            {"timestamp": (datetime.now() - timedelta(days=1)).isoformat(), "location": "Portland, OR", "status": "Out for delivery"},
            {"timestamp": datetime.now().isoformat(), "location": "Portland, OR", "status": "Delivered"},
        ]
    },
    "TRK005555555": {
        "status": "Processing",
        "origin": "Boston, MA",
        "destination": "Miami, FL",
        "current_location": "Boston, MA",
        "estimated_delivery": (datetime.now() + timedelta(days=5)).isoformat(),
        "created_at": datetime.now().isoformat(),
        "events": [
            {"timestamp": datetime.now().isoformat(), "location": "Boston, MA", "status": "Order received"},
        ]
    }
}

@app.route('/')
def index():
    """Serve the frontend HTML"""
    return send_from_directory('static', 'index.html')

@app.route('/api')
def api_info():
    return jsonify({
        "message": "Logistics Tracking API",
        "version": "1.0",
        "endpoints": {
            "GET /health": "Health check",
            "GET /track/<tracking_number>": "Get tracking information",
            "POST /track": "Create a new tracking (demo)"
        }
    })

@app.route('/health')
def health():
    return jsonify({"status": "healthy"}), 200

@app.route('/track/<tracking_number>', methods=['GET'])
def track_shipment(tracking_number):
    """Get tracking information for a shipment"""
    tracking_number = tracking_number.upper()
    
    if tracking_number in TRACKING_DATA:
        return jsonify({
            "success": True,
            "tracking_number": tracking_number,
            "data": TRACKING_DATA[tracking_number]
        }), 200
    else:
        return jsonify({
            "success": False,
            "error": f"Tracking number '{tracking_number}' not found",
            "sample_tracking_numbers": list(TRACKING_DATA.keys())
        }), 404

@app.route('/track', methods=['POST'])
def create_tracking():
    """Create a new tracking (demo endpoint)"""
    data = request.get_json()
    
    if not data or 'origin' not in data or 'destination' not in data:
        return jsonify({
            "error": "Missing required fields: origin, destination"
        }), 400
    
    # Generate tracking number
    tracking_num = f"TRK{random.randint(100000000, 999999999)}"
    
    tracking = {
        "status": "Processing",
        "origin": data.get('origin'),
        "destination": data.get('destination'),
        "current_location": data.get('origin'),
        "estimated_delivery": (datetime.now() + timedelta(days=3)).isoformat(),
        "created_at": datetime.now().isoformat(),
        "events": [
            {"timestamp": datetime.now().isoformat(), "location": data.get('origin'), "status": "Order received"}
        ]
    }
    
    TRACKING_DATA[tracking_num] = tracking
    
    return jsonify({
        "success": True,
        "tracking_number": tracking_num,
        "data": tracking
    }), 201

if __name__ == '__main__':
    port = int(os.environ.get('PORT', 5000))
    app.run(host='0.0.0.0', port=port, debug=False)
