import api from './axios'

export const getStatsSummary = (params) =>
  api.get('/api/stats/summary', { params })
