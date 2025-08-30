from flask import Flask, jsonify
import json
import os

app = Flask(__name__)

BASE_DIR = os.path.dirname(os.path.abspath(__file__))
LAWYERS_FILE = os.path.join(BASE_DIR, 'lawyers.json')
LAWFIRMS_FILE = os.path.join(BASE_DIR, 'lawfirms.json')

@app.route('/api/verify/lawyer/<bar_number>/', methods=['GET'])
def verify_lawyer(bar_number):
    with open(LAWYERS_FILE, 'r') as f:
        lawyers = json.load(f)
    for lawyer in lawyers:
        if lawyer['bar_number'] == bar_number:
            return jsonify(lawyer)
    return jsonify({'error': 'Lawyer not found'}), 404

@app.route('/api/verify/lawfirm/<registration_number>/', methods=['GET'])
def verify_lawfirm(registration_number):
    with open(LAWFIRMS_FILE, 'r') as f:
        lawfirms = json.load(f)
    for firm in lawfirms:
        if firm['registration_number'] == registration_number:
            return jsonify(firm)
    return jsonify({'error': 'Law Firm not found'}), 404

if __name__ == '__main__':
    app.run(debug=True)
