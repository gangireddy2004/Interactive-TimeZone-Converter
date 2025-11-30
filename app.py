from flask import Flask, render_template, request, jsonify
from time_utils import get_time_in_zone, convert_time, get_all_timezones
from ai_assistant import process_query
import os

app = Flask(__name__)

@app.route('/')
def index():
    return render_template('index.html', timezones=get_all_timezones())

@app.route('/api/convert', methods=['POST'])
def api_convert():
    data = request.json
    source_time = data.get('time')
    source_zone = data.get('source_zone')
    target_zone = data.get('target_zone')
    
    try:
        result = convert_time(source_time, source_zone, target_zone)
        return jsonify({'success': True, 'result': result})
    except Exception as e:
        return jsonify({'success': False, 'error': str(e)})

@app.route('/api/chat', methods=['POST'])
def api_chat():
    data = request.json
    user_message = data.get('message')
    
    response = process_query(user_message)
    return jsonify({'response': response})

if __name__ == '__main__':
    app.run(debug=True)
