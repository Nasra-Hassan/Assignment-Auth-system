import { useAuth } from "../context/AuthContext";
import { useNavigate } from "react-router-dom";

function Dashboard() {
  const { user, logout } = useAuth();
  const navigate = useNavigate();

  const handleLogout = () => {
    logout();
    navigate("/login");
  };

  return (
    <div style={{ padding: "40px" }}>
      <h1>Dashboard</h1>

      <h2>Welcome, {user?.username} 👋</h2>

      <p>Email: {user?.email}</p>

      <button onClick={handleLogout}>
        Logout
      </button>

      <hr />

      <h3>Your Tasks</h3>

      <p>No tasks yet.</p>
    </div>
  );
}

export default Dashboard;