import axios from 'axios';

const apiClient = axios.create({
  baseURL: 'http://localhost:5000/api', // Update with your backend API URL
  headers: {
    'Content-Type': 'application/json',
  },
});

apiClient.interceptors.response.use(
  response => response,
  error => {
    // Handle errors globally if needed
    return Promise.reject(error);
  }
);

export default apiClient;