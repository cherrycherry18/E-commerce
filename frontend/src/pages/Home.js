import React, { useEffect, useState } from "react";
import { useLocation } from "react-router-dom";
import { getAllProducts } from "../services/productService";
import ProductCard from "../components/ProductCard";

const Home = () => {
  const [products, setProducts] = useState([]);
  const [loading, setLoading] = useState(true);
  const [searchTerm, setSearchTerm] = useState("");

  const query = new URLSearchParams(useLocation().search);
  const category = query.get("category");

  useEffect(() => {
    const fetchProducts = async () => {
      try {
        setLoading(true);
        const data = await getAllProducts(category, searchTerm);
        setProducts(data);
        setLoading(false);
      } catch (err) {
        console.error("Failed to fetch products", err);
        setLoading(false);
      }
    };
    fetchProducts();
  }, [category, searchTerm]);

  const handleSearch = (e) => {
    e.preventDefault();
    // Search is handled by the useEffect when searchTerm changes
  };

  return (
    <div className="home-page">
      {!category && (
        <div className="hero-section">
          <div className="container">
            <h1>Welcome to Shopy! 🛍️</h1>
            <p>Discover amazing products at great prices</p>
            <form onSubmit={handleSearch} className="search-form">
              <input
                type="text"
                placeholder="Search products..."
                value={searchTerm}
                onChange={(e) => setSearchTerm(e.target.value)}
                className="search-input"
              />
              <button type="submit" className="btn btn-primary">Search</button>
            </form>
          </div>
        </div>
      )}

      <div className="container">
        {!category && (
          <div className="categories-section">
            <h2>Shop by Category</h2>
            <div className="categories-grid">
              <a href="/?category=Mobiles" className="category-card">
                <div className="category-icon">📱</div>
                <h3>Mobiles</h3>
                <p>Latest smartphones</p>
              </a>
              <a href="/?category=Fashion" className="category-card">
                <div className="category-icon">👕</div>
                <h3>Fashion</h3>
                <p>Trendy clothing</p>
              </a>
              <a href="/?category=Electronics" className="category-card">
                <div className="category-icon">💻</div>
                <h3>Electronics</h3>
                <p>Gadgets & devices</p>
              </a>
              <a href="/?category=Kitchen" className="category-card">
                <div className="category-icon">🍳</div>
                <h3>Kitchen</h3>
                <p>Appliances & tools</p>
              </a>
            </div>
          </div>
        )}

        <div className="page-header">
          <h2>{category ? `${category} Products` : "All Products"}</h2>
          {searchTerm && (
            <p>Search results for: "{searchTerm}"</p>
          )}
          {category && (
            <a href="/" className="btn btn-outline">← Back to Home</a>
          )}
        </div>

        {loading ? (
          <div className="loading-container">
            <div className="loading"></div>
            <span className="loading-text">Loading products...</span>
          </div>
        ) : products.length === 0 ? (
          <div className="empty-state">
            <h3>No products found</h3>
            <p>Try adjusting your search or browse different categories.</p>
          </div>
        ) : (
          <div className="product-grid">
            {products.map((product) => (
              <ProductCard key={product.id} product={product} />
            ))}
          </div>
        )}
      </div>
    </div>
  );
};

export default Home;
