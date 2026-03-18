from flask import Flask, render_template, request, jsonify
from src.logic import analyze_network

app = Flask(__name__)

@app.route("/")
def index():
    """Renders the main network analysis dashboard."""
    return render_template("index.html")

@app.route("/analyze", methods=["POST"])
def analyze():
    """
    Receives network parameters and returns intelligent recommendations.
    Expected JSON: {bandwidth, latency, devices, usage_type}
    """
    try:
        data = request.get_json() if request.is_json else request.form
        
        # Extract inputs with defaults
        bandwidth = float(data.get("bandwidth", 0))
        latency = float(data.get("latency", 0))
        devices = int(data.get("devices", 1))
        usage_type = data.get("usage_type", "Browsing")
        
        # Analyze data
        result = analyze_network(bandwidth, latency, devices, usage_type)
        
        # Return structured analysis (as JSON for a modern AJAX feel)
        return jsonify({
            "success": True,
            "status": result["status"],
            "recommendations": result["recommendations"]
        })
    
    except Exception as e:
        return jsonify({
            "success": False,
            "error": str(e)
        }), 400

if __name__ == "__main__":
    app.run(debug=True, port=5000)
