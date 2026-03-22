# Import the necessary modules
from flask import Flask, render_template, url_for, redirect, request
app = Flask(__name__)

# route to dashboard
@app.route('/')
def dashboard():
	return render_template('dashboard.html')


# GET, POST route to create a task
@app.route('/create_task', methods=['GET', 'POST'])
def create_task():
    if request.method == 'POST': 
        title = request.form.get('title')
        description = request.form.get('description')
        #request.form.get('title')
        #request.form.get('description')
        priority = request.form.get('priority')

        print(f'Title: {title}')
        print(f'Description: {description}')
        print(f'Priority: {priority}')
        return redirect(url_for('dashboard'))
    else: 
        return render_template('create_task.html')
# GET, POST route to update a task
@app.route('/update_task', methods=['GET', 'POST'])
def update_task():
    if request.method == 'POST': 
        task_id = request.form.get('id')
        print(f'TaskId: {task_id}')
        return redirect(url_for('dashboard'))
    if request.method == 'GET':
        return render_template('update_task.html')

# GET, POST route to delete a task
@app.route('/delete_task', methods=['GET', 'POST'])
def delete_task():
    if request.method == 'POST':
        task_id = request.form.get('id')
        print(f'TaskId: {task_id}')
        return redirect(url_for('dashboard'))
    else:
        return render_template('delete_task.html')
	
if __name__ == '__main__':
	app.run()