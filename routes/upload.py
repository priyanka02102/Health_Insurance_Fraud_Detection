
from flask import Blueprint, request, jsonify
from services.csv_validator import validate_csv

upload_bp = Blueprint('upload', __name__)

@upload_bp.route('/api/upload', methods=['POST'])
def upload_file():

    if 'file' not in request.files:
        return jsonify({"error": "No file uploaded"}), 400

    file = request.files['file']

    if file.filename == '':
        return jsonify({"error": "No file selected"}), 400

    if not file.filename.lower().endswith('.csv'):
        return jsonify({"error": "Please upload a CSV file"}), 400

    df, error = validate_csv(file)

    if error:
        return jsonify({"error": error}), 400

    return jsonify({
        "message": "CSV validation successful",
        "rows": len(df),
        "columns": list(df.columns)
    }), 200
