import axios from 'axios'

const API_BASE = import.meta.env.VITE_API_BASE_URL || 'http://localhost:8000'

const client = axios.create({
  baseURL: API_BASE,
  timeout: 10000,
})

export const getSummary = () => client.get('/api/dashboard/summary').then(r => r.data)
export const getCityWise = () => client.get('/api/dashboard/city-wise').then(r => r.data)
export const getCategoryWise = () => client.get('/api/dashboard/category-wise').then(r => r.data)
export const getSourceWise = () => client.get('/api/dashboard/source-wise').then(r => r.data)
