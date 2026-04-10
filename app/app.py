from flask import Flask, jsonify
import datetime
import os

app = Flask(__name__)

@app.route('/')
def home():
    return '<h1>Hello from Nisha DevOps Project!</h1>'

@app.route('/health')
def health():
    return jsonify({
        "status": "healthy",
        "author": "Nisha"
    })

if __name__ == '__main__':
   app.run(host='0.0.0.0', port=5000)
