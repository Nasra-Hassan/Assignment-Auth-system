function TaskCard({ task, onDelete, onToggleComplete }) {
  return (
    <div
      style={{
        border: "1px solid #ccc",
        borderRadius: "8px",
        padding: "15px",
        marginBottom: "15px",
      }}
    >
      <h3>{task.title}</h3>

      <p>{task.description || "No description"}</p>

      <p>
        <strong>Status:</strong>{" "}
        {task.completed ? "✅ Completed" : "⏳ Pending"}
      </p>

      <button onClick={() => onToggleComplete(task)}>
        {task.completed ? "Mark Pending" : "Mark Complete"}
      </button>

      {" "}

      <button
        onClick={() => onDelete(task.id)}
        style={{ marginLeft: "10px" }}
      >
        Delete
      </button>
    </div>
  );
}

export default TaskCard;