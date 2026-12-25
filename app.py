from flask import Flask, jsonify, request

app = Flask(__name__)

tasks = {}
next_id = 1

@app.route('/tasks', methods=['GET'])
def get_tasks():
    return jsonify(tasks), 200

@app.route('/tasks/<int:task_id>', methods=['GET'])
def get_task(task_id):
    task = tasks.get(task_id)
    if task is None:
        return jsonify({'error': 'Task not found'}), 404
    return jsonify(task), 200

@app.route('/tasks', methods=['POST'])
def create_task():
    global next_id
    task_data = request.json
    task_data['id'] = next_id
    tasks[next_id] = task_data
    next_id += 1
    return jsonify(task_data), 201

@app.route('/tasks/<int:task_id>', methods=['PUT'])
def update_task(task_id):
    task = tasks.get(task_id)
    if task is None:
        return jsonify({'error': 'Task not found'}), 404
    task_data = request.json
    task.update(task_data)
    return jsonify(task), 200

@app.route('/tasks/<int:task_id>', methods=['DELETE'])
def delete_task(task_id):
    task = tasks.pop(task_id, None)
    if task is None:
        return jsonify({'error': 'Task not found'}), 404
    return jsonify({'result': 'Task deleted'}), 200

if __name__ == '__main__':
    app.run(host='0.0.0.0')