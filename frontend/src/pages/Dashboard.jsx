import { useEffect, useState } from "react";
import { useNavigate } from "react-router-dom";

import api from "../services/api";
import { useAuth } from "../context/AuthContext";

import TaskForm from "../components/TaskForm";
import TaskCard from "../components/TaskCard";

function Dashboard() {
  const { user, logout } = useAuth();
  const navigate = useNavigate();

  const [tasks, setTasks] = useState([]);

  useEffect(() => {
    fetchTasks();
  }, []);

  const fetchTasks = async () => {
    try {
      const response = await api.get("/tasks/");
      setTasks(response.data);
    } catch (error) {
      console.error("Error fetching tasks:", error);
    }
  };

  const addTask = async (taskData) => {
    try {
      await api.post("/tasks/", taskData);

      // Reload tasks after creating one
      fetchTasks();
    } catch (error) {
      console.error("Error creating task:", error);
    }
  };

  const deleteTask = async (taskId) => {
    try {
      await api.delete(`/tasks/${taskId}`);

      // Remove the deleted task from state
      setTasks((previousTasks) =>
        previousTasks.filter((task) => task.id !== taskId)
      );
    } catch (error) {
      console.error("Error deleting task:", error);
    }
  };

  const toggleComplete = async (task) => {
  try {
    await api.put(`/tasks/${task.id}`, {
      title: task.title,
      description: task.description,
      completed: !task.completed,
    });

    fetchTasks();
  } catch (error) {
    console.error("Error updating task:", error);
  }
};

  const handleLogout = () => {
    logout();
    navigate("/login");
  };

  return (
    <div
      style={{
        maxWidth: "700px",
        margin: "40px auto",
        padding: "20px",
      }}
    >
      <h1>Task Dashboard</h1>

      <h2>Welcome, {user?.username} 👋</h2>

      <p>{user?.email}</p>

      <button onClick={handleLogout}>
        Logout
      </button>

      <hr />

      <TaskForm onAddTask={addTask} />

      <hr />

      <h2>Your Tasks</h2>

      {tasks.length === 0 ? (
        <p>No tasks found.</p>
      ) : (
        tasks.map((task) => (
          <TaskCard
            key={task.id}
            task={task}
            onDelete={deleteTask}
            onToggleComplete={toggleComplete}
          />
        ))
      )}
    </div>
  );
}

export default Dashboard;