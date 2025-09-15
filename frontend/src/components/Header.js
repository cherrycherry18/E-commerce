import React, { useEffect, useState } from "react";
import { Link, NavLink } from "react-router-dom";
import { getCategories } from "../services/productService";
import { useAuth } from "../context/AuthContext";
import { useCart } from "../context/CartContext";
import { useTheme } from "../context/ThemeContext";

const Header = () => {
  const [categories, setCategories] = useState([]);
  const { user, logout } = useAuth();
  const { getTotalItems } = useCart();
  const { isDarkMode, toggleTheme } = useTheme();

  useEffect(() => {
    const fetchCategories = async () => {
      try {
        const data = await getCategories();
        setCategories(data);
      } catch (err) {
        console.error("Failed to fetch categories", err);
      }
    };
    fetchCategories();
  }, []);

  return (
    <header className="navbar">
      <div className="container" style={{ gap: 'var(--spacing-lg)' }}>
        <div className="logo" style={{ minWidth: '140px' }}>
          <Link to="/">🛍️ Shopy</Link>
        </div>
        
        <nav className="nav-links" style={{ flex: 1, justifyContent: 'center', flexWrap: 'nowrap' }}>
          <NavLink to="/" className={({ isActive }) => isActive ? "active" : undefined}>Home</NavLink>
          {categories.map((cat, index) => (
            <NavLink key={index} to={`/?category=${cat}`} className={({ isActive }) => isActive ? "active" : undefined}>
              {cat}
            </NavLink>
          ))}
        </nav>
        
        <div className="actions" style={{ minWidth: '320px', justifyContent: 'flex-end', flexWrap: 'nowrap' }}>
          <NavLink to="/cart" className={({ isActive }) => `cart-link ${isActive ? 'active' : ''}`}>
            🛒 Cart ({getTotalItems()})
          </NavLink>
          
          <button 
            onClick={toggleTheme} 
            className="theme-toggle"
            title={isDarkMode ? "Switch to Light Mode" : "Switch to Dark Mode"}
          >
            {isDarkMode ? "☀️" : "🌙"}
          </button>
          
          {user ? (
            <div className="user-menu" style={{ display: 'flex', alignItems: 'center', gap: 'var(--spacing-sm)', whiteSpace: 'nowrap' }}>
              <span className="username">👤 {user.username}</span>
              <NavLink to="/orders" className={({ isActive }) => isActive ? 'active' : undefined}>Orders</NavLink>
              <button onClick={logout} className="btn btn-outline">Logout</button>
            </div>
          ) : (
            <>
              <NavLink to="/login" className={({ isActive }) => isActive ? 'active' : undefined}>Login</NavLink>
              <NavLink to="/register" className={({ isActive }) => isActive ? 'active' : undefined}>Register</NavLink>
            </>
          )}
        </div>
      </div>
    </header>
  );
};

export default Header;
