import api from "./api";

export const getAllProducts = async (category = null, search = null) => {
  const params = new URLSearchParams();
  if (category) params.append('category', category);
  if (search) params.append('search', search);
  
  const queryString = params.toString();
  const res = await api.get(`/products/${queryString ? '?' + queryString : ''}`);
  return res.data;
};

export const getProductById = async (id) => {
  const res = await api.get(`/products/${id}`);
  return res.data;
};

export const getCategories = async () => {
  const res = await api.get("/products/categories/list");
  return res.data;
};
