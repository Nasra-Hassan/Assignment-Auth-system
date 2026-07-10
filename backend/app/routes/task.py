from flask import Blueprint

task_bp = Blueprint(
    "tasks",
    __name__,
    url_prefix="/tasks"
)


@task_bp.get("/")
def task_home():
    return {
        "message": "Task routes working"
    }