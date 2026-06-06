from flask import Flask, render_template, request, redirect

tasks = []

app = Flask(__name__)

@app.route('/')
def home():
    return render_template('index.html', tasks=tasks)

@app.route('/add', methods=['POST'])
def add():
    tasks.append(request.form['task'])
    return redirect('/')

if __name__ == '__main__':
    app.run(debug=True)