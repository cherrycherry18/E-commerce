import React, { useState } from "react";
import { useAuth } from "../context/AuthContext";
import { useNavigate, Link } from "react-router-dom";

export default function Register() {
  const { register } = useAuth();
  const navigate = useNavigate();
  const [form, setForm] = useState({ username: "", email: "", password: "" });
  const [loading, setLoading] = useState(false);
  const [error, setError] = useState("");

  const submit = async (e) => {
    e.preventDefault();
    setLoading(true);
    setError("");

    try {
      await register(form.username, form.email, form.password);
      navigate("/");
    } catch (err) {
      console.error("Registration error:", err);
      setError(err.response?.data?.detail || "Registration failed. Please try again.");
    } finally {
      setLoading(false);
    }
  };

  return (
    <div className="form-container">
      <h2 className="form-title">Join Shopy</h2>
      
      {error && (
        <div style={{ 
          color: 'var(--danger-color)', 
          backgroundColor: '#ffe6e6', 
          padding: 'var(--spacing-sm)', 
          borderRadius: 'var(--radius-sm)',
          marginBottom: 'var(--spacing-md)',
          border: '1px solid var(--danger-color)'
        }}>
          {error}
        </div>
      )}

      <form onSubmit={submit}>
        <div className="form-group">
          <label className="form-label">Username</label>
          <input 
            type="text"
            className="form-input"
            placeholder="Choose a username"
            value={form.username}
            onChange={e => setForm({...form, username: e.target.value})}
            required
            minLength={3}
          />
        </div>

        <div className="form-group">
          <label className="form-label">Email</label>
          <input 
            type="email"
            className="form-input"
            placeholder="Enter your email"
            value={form.email}
            onChange={e => setForm({...form, email: e.target.value})}
            required
          />
        </div>

        <div className="form-group">
          <label className="form-label">Password</label>
          <input 
            type="password"
            className="form-input"
            placeholder="Create a password"
            value={form.password}
            onChange={e => setForm({...form, password: e.target.value})}
            required
            minLength={6}
          />
        </div>

        <button 
          type="submit" 
          className="btn btn-primary w-100"
          disabled={loading}
        >
          {loading ? "Creating Account..." : "Create Account"}
        </button>
      </form>

      <div className="form-footer">
        <p>Already have an account? <Link to="/login">Login here</Link></p>
      </div>
    </div>
  );
}
