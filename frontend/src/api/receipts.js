import api from './axios'

export const uploadReceipt = (formData) =>
  api.post('/api/receipts/upload', formData, {
    headers: { 'Content-Type': 'multipart/form-data' },
  })

export const getReceipts = (params) =>
  api.get('/api/receipts', { params })

export const getReceipt = (id) =>
  api.get(`/api/receipts/${id}`)

export const updateReceipt = (id, data) =>
  api.put(`/api/receipts/${id}`, data)

export const deleteReceipt = (id) =>
  api.delete(`/api/receipts/${id}`)
