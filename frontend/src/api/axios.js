import axios from 'axios'

// vite.config.js proxy 설정으로 /api → localhost:8000 으로 자동 프록시됨
const api = axios.create({
  baseURL: '',
  timeout: 15000,
})

api.interceptors.response.use(
  (response) => response.data,
  (error) => {
    const message =
      error.response?.data?.error?.message || '서버 오류가 발생했습니다.'
    return Promise.reject(new Error(message))
  }
)

export default api
