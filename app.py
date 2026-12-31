from flask import Flask

# Create the Flask application instance
app = Flask(__name__)


@app.route('/')
def home():
    return (
        '<h1>SANAFATIMA AKHTAR BHATARE</h1>'
        '<p>Flask backend server is running smoothly on localhost!</p>'
    )


@app.route('/about')
def about():
    return '<h2>About</h2><p>Continuous Flask Internship Project built with Python.</p>'

@app.route('/contact')
def contact():
    return (
        '<h2>Contact</h2>'
        '<p>Email: abcd@gmail.com</p>'
        '<p>Helpline: +91-12345-12345</p>'
    )


if __name__ == '__main__':
    # debug=True enables auto-reload on file save and helpful error tracebacks
    app.run(host='127.0.0.1', port=5000, debug=True)
