import React from 'react';
import { useAuth } from '../context/AuthContext';
import { useNavigate } from 'react-router-dom';

const Dashboard = () => {
  const { user, logout } = useAuth();
  const navigate = useNavigate();

  const handleLogout = () => {
    logout();
    navigate('/login');
  };

  if (!user) {
    return <div>Loading...</div>;
  }

  return (
    <div className="container">
      <div className="dashboard">
        <h1>Welcome, {user.full_name}! 🎉</h1>
        <p>You have successfully logged into your account.</p>
        
        <div className="user-info">
          <h3>Your Profile Information</h3>
          <p><strong>Username:</strong> {user.username}</p>
          <p><strong>Email:</strong> {user.email}</p>
          <p><strong>Full Name:</strong> {user.full_name}</p>
          <p><strong>User ID:</strong> {user.id}</p>
        </div>

        <div style={{ marginTop: '30px' }}>
          <h3>What you can do:</h3>
          <ul style={{ textAlign: 'left', marginTop: '15px' }}>
            <li>✅ Your authentication is working perfectly</li>
            <li>✅ Your session is secure with JWT tokens</li>
            <li>✅ Your data is stored safely in PostgreSQL</li>
            <li>✅ Full validation is implemented on both frontend and backend</li>
          </ul>
        </div>

        <button onClick={handleLogout} className="logout-btn">
          Logout
        </button>
      </div>
    </div>
  );
};

export default Dashboard;
