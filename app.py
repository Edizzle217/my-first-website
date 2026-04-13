# Flask application main file

from flask import Flask

app = Flask(__name__)

@app.route('/')
def home():
    return 'Welcome to the Investment Website!'

if __name__ == '__main__':
    app.run(debug=True)