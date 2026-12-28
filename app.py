from flask import Flask, render_template

app = Flask(__name__)

@app.route('/')
def hello_world():
    return 'Hello, World!'

@app.route('/test')
def test():
    return 'This is a test route.'

@app.route('/renderhtml')
def renderhtml():
    return render_template('index.html', name='John Doe', age=30)

if __name__ == '__main__':
    app.run(debug=True)