import asyncio
from flask import Flask, render_template
from main import scan

app = Flask(__name__)

@app.route('/')
def index():
    devices = asyncio.run(scan(timeout=5))
    return render_template('index.html', devices=devices)

if __name__ == '__main__':
    app.run()
