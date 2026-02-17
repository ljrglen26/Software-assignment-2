server.py 

from flask import Flask, render_template

app = Flask(__name__)

@app.route('/create_task ', methods=['GET'])
def create_task():
    return render_template('create_task.html')

@app.rooute('/delete_task', methods=['GET'])
def delete_task():
    return render_template('delete_task.html')

@app.route ('/update_task', methods=['GET'])
def update_task():
    return render_template('update_task.html')

if __name__ == '__main__':
    app.run