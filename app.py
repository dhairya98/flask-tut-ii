from flask import Flask, redirect, render_template, request
from flask_sqlalchemy import SQLAlchemy

app = Flask(__name__)
app.config['SQLALCHEMY_DATABASE_URI'] = 'sqlite:///mydatabase.db'
db=SQLAlchemy(app)

class Todo(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    title = db.Column(db.String(100), nullable=False)
    description = db.Column(db.String(200), nullable=False)

    def __repr__(self):
        return f'<Todo {self.title}>'

@app.route('/')
def hello_world():
    return 'Hello, World!'

@app.route('/todos')
def get_todos():
    todos = Todo.query.all()
    return render_template('index.html', todos=todos)

@app.route('/add_todo', methods=['POST'])
def add_todo():
    title = request.form['title']
    description = request.form['description']
    todo = Todo(title=title, description=description)
    db.session.add(todo)
    db.session.commit()
    return redirect('/todos')

@app.route('/delete/<int:todo_id>', methods=['POST'])
def delete_todo(todo_id):
    todo = Todo.query.get(todo_id)
    if todo:
        db.session.delete(todo)
        db.session.commit()
    return redirect('/todos')

@app.route('/update/<int:todo_id>', methods=['GET', 'POST'])
def update_todo(todo_id):
    todo = Todo.query.get_or_404(todo_id)
    if request.method == 'POST':
        todo.title = request.form['title']
        todo.description = request.form['description']
        db.session.commit()
        return redirect('/todos')
    return render_template('update.html', todo=todo)


@app.route('/test')
def test():
    return 'This is a test route.'

@app.route('/renderhtml')
def renderhtml():
    return render_template('index.html')

@app.route('/about')
def about():
    return render_template('about.html', title='About Us', description='This is the about page.')

with app.app_context():
    db.create_all()

if __name__ == '__main__':
    app.run(debug=True, port=5001)
