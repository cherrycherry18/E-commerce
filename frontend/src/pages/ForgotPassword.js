import React, { useState } from "react";
import api from "../services/api";

export default function ForgotPassword() {
  const [email, setEmail] = useState("");
  const [password, setPassword] = useState("");
  const [step, setStep] = useState(1);
  const [message, setMessage] = useState("");
  const [code, setCode] = useState("");
  const [loading, setLoading] = useState(false);

  const requestCode = async (e) => {
    e.preventDefault();
    setLoading(true);
    setMessage("");
    try {
      await api.post("/auth/forgot", { email });
      setStep(2);
      setMessage("A reset code was sent to your email (mock).");
    } catch (err) {
      setMessage(err.response?.data?.detail || "Failed to request reset code");
    } finally {
      setLoading(false);
    }
  };

  const resetPassword = async (e) => {
    e.preventDefault();
    setLoading(true);
    setMessage("");
    try {
      await api.post("/auth/reset", { email, code, new_password: password });
      setMessage("Password updated successfully. You can login now.");
    } catch (err) {
      setMessage(err.response?.data?.detail || "Failed to reset password");
    } finally {
      setLoading(false);
    }
  };

  return (
    <div className="form-container">
      <h2 className="form-title">Forgot Password</h2>
      {message && <p className="text-center" style={{ marginBottom: 'var(--spacing-md)', color: 'var(--text-secondary)' }}>{message}</p>}
      {step === 1 ? (
        <form onSubmit={requestCode}>
          <div className="form-group">
            <label className="form-label">Email</label>
            <input type="email" className="form-input" placeholder="Enter your email" value={email} onChange={e => setEmail(e.target.value)} required />
          </div>
          <button type="submit" className="btn btn-primary w-100" disabled={loading}>{loading ? "Sending..." : "Send Reset Code"}</button>
        </form>
      ) : (
        <form onSubmit={resetPassword}>
          <div className="form-group">
            <label className="form-label">Reset Code</label>
            <input className="form-input" placeholder="Enter the code" value={code} onChange={e => setCode(e.target.value)} required />
          </div>
          <div className="form-group">
            <label className="form-label">New Password</label>
            <input type="password" className="form-input" placeholder="Enter new password" value={password} onChange={e => setPassword(e.target.value)} required />
          </div>
          <button type="submit" className="btn btn-primary w-100" disabled={loading}>{loading ? "Updating..." : "Update Password"}</button>
        </form>
      )}
    </div>
  );
}
