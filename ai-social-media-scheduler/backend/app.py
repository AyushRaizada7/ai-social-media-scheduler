from flask import Flask, request, jsonify
from scheduler import suggest_post_time, generate_caption
import sqlite3

app = Flask(__name__)

@app.route('/schedule', methods=['POST'])
def schedule_post():
    data = request.json
    caption = generate_caption(data['topic'])
    best_time = suggest_post_time()
    return jsonify({
        "platform": data['platform'],
        "topic": data['topic'],
        "suggested_caption": caption,
        "best_time": best_time
    })

if __name__ == '__main__':
    app.run(debug=True)
