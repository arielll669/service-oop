from flask import Flask, render_template
from flask_cors import CORS
from routes.customers_routes import customers_bp
import os

# Initialize Flask
app = Flask(__name__)

# Configure CORS to allow requests from any origin
CORS(app)

# Register customers routes
app.register_blueprint(customers_bp)

# Serve the frontend (index.html)
@app.route('/')
def home():
    return render_template('index.html')

# Run server
if __name__ == '__main__':
    # Get port from environment variable (for Render) or default to 5002
    port = int(os.environ.get('PORT', 5002))
    print(f"Customers Service running on http://localhost:{port}")
    app.run(debug=True, host='0.0.0.0', port=port)
