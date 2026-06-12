from flask import Flask, render_template, request, redirect, url_for
import sqlite3


app = Flask(__name__)
DB_Name = "TODO.db"


def init_db():
    """ Create the table todos if it doesn't exits. """
    with sqlite3.connect(DB_Name) as conn:
        cursor = conn.cursor()
        cursor.execute('''
                CREATE TABLE IF NOT EXISTS todos(
                       id INTEGER PRIMARY KEY AUTOINCREMENT,
                       task TEXT NOT NULL
                )
        ''')
        conn.commit()


init_db()


#------routes------


@app.route('/')
@app.route('/')
def index():
    with sqlite3.connect(DB_Name) as conn:
        cursor = conn.cursor()
        cursor.execute("SELECT * FROM todos")
        tasks = cursor.fetchall()

    msg = request.args.get('msg')

    return render_template(
        'index.html',
        tasks=tasks,
        msg=msg
    )


@app.route('/add', methods=['POST'])
def add():
    task_content = request.form.get('task')

    if task_content:
        with sqlite3.connect(DB_Name) as conn:
            cursor = conn.cursor()
            cursor.execute(
                "INSERT INTO todos(task) VALUES(?)",
                (task_content,)
            )
            conn.commit()

    return redirect(url_for('index', msg='added'))


@app.route('/update/<int:id>', methods=['POST'])
def update(id):
    new_content = request.form.get('new-task')

    if new_content:
        with sqlite3.connect(DB_Name) as conn:
            cursor = conn.cursor()
            cursor.execute(
                "UPDATE todos SET task=? WHERE id=?",
                (new_content, id)
            )
            conn.commit()

    return redirect(url_for('index', msg='updated'))

@app.route('/delete/<int:id>')
def delete(id):
    """DELETE: Deleting an existing task's data."""
    with sqlite3.connect(DB_Name) as conn:
        cursor = conn.cursor()
        cursor.execute("delete from todos where id=?", (id,))
        conn.commit()
    return redirect(url_for('index'))




if __name__ == '__main__':
    app.run(debug=True)

