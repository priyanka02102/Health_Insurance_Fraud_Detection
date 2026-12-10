
from flask import Flask
from routes.upload import upload_bp

app = Flask(__name__)

# Register the upload API
app.register_blueprint(upload_bp)

@app.route('/')
def home():
    return "Healthcare Fraud Detection Backend is Running!"

if __name__ == '__main__':
    app.run(debug=True)
