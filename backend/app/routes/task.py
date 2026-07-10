from flask import Blueprint, request, jsonify
from flask_jwt_extended import jwt_required, get_jwt_identity

from app.extensions import db
from app.models import Task
from app.schemas import TaskSchema

task_bp = Blueprint(
    "tasks",
    __name__,
    url_prefix="/tasks"
)


@task_bp.post("/")
@jwt_required()
def create_task():
    schema = TaskSchema()

    try:
        data = schema.load(request.get_json())
    except Exception as err:
        return jsonify({"error": str(err)}), 400

    task = Task(
        title=data["title"],
        description=data.get("description", ""),
        user_id=get_jwt_identity()
    )

    db.session.add(task)
    db.session.commit()

    return jsonify({
        "message": "Task created successfully.",
        "task": {
            "id": task.id,
            "title": task.title,
            "description": task.description,
            "completed": task.completed
        }
    }), 201
    
@task_bp.get("/")
@jwt_required()
def get_tasks():
    user_id = get_jwt_identity()

    tasks = Task.query.filter_by(user_id=user_id).all()

    schema = TaskSchema(many=True)

    return jsonify(schema.dump(tasks)), 200    
  
@task_bp.put("/<int:task_id>")
@jwt_required()
def update_task(task_id):
    user_id = get_jwt_identity()

    task = Task.query.filter_by(id=task_id, user_id=user_id).first()

    if not task:
        return jsonify({
            "error": "Task not found."
        }), 404

    data = request.get_json()

    task.title = data.get("title", task.title)
    task.description = data.get("description", task.description)
    task.completed = data.get("completed", task.completed)

    db.session.commit()

    return jsonify({
        "message": "Task updated successfully."
    }), 200  
    
@task_bp.delete("/<int:task_id>")
@jwt_required()
def delete_task(task_id):
    user_id = get_jwt_identity()

    task = Task.query.filter_by(id=task_id, user_id=user_id).first()

    if not task:
        return jsonify({
            "error": "Task not found."
        }), 404

    db.session.delete(task)
    db.session.commit()

    return jsonify({
        "message": "Task deleted successfully."
    }), 200