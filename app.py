import sqlite3

from flask import Flask, request

app = Flask(__name__)

def get_dib():
    return sqlite3.connect('notes.db')

@app.route('/search')
def search():
    title = request.args.get('title','')
    db = get_db()
    rows = db.execute('SELECT id, title  FROM notes WHERE title = ?', (title,)).fetchall()
    return {'results':[{'id': r[0],'title': r[1]} for r in rows]}

if __name__ == '__main__':
  app.run(debug=False)

#True to False to turn debug mode off
