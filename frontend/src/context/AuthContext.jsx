
import React, { createContext, useState, useEffect } from 'react';
import client from '../api/client';

export const AuthContext = createContext();

export const AuthProvider = ({ children }) => {
  const [user, setUser] = useState(() => {
    const storedRole = localStorage.getItem('role');
    const storedName = localStorage.getItem('fullName');

    if (storedRole) {
      return { role: storedRole, fullName: storedName || '' };
    }

    return null;
  });

  const [token, setToken] = useState(
    localStorage.getItem('token') || ''
  );

  useEffect(() => {
    if (token) {
      client.defaults.headers.common['Authorization'] =
        `Bearer ${token}`;
    } else {
      delete client.defaults.headers.common['Authorization'];
    }
  }, [token]);

  const login = async (email, password) => {
    const formData = new FormData();
    formData.append('username', email);
    formData.append('password', password);

    const res = await client.post('/auth/login', formData, {
      headers: {
        'Content-Type': 'multipart/form-data'
      }
    });

    const accessToken = res.data.access_token;
    const role = res.data.user.role;
    const fullName = res.data.user.name;

    localStorage.setItem('token', accessToken);
    localStorage.setItem('role', role);
    localStorage.setItem('fullName', fullName);

    setToken(accessToken);
    setUser({ role, fullName });
  };

  const logout = () => {
    localStorage.removeItem('token');
    localStorage.removeItem('role');
    localStorage.removeItem('fullName');

    setToken('');
    setUser(null);
  };

  return (
    <AuthContext.Provider value={{ user, token, login, logout }}>
      {children}
    </AuthContext.Provider>
  );
};
