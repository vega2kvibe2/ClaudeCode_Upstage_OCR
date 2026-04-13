import axios from 'axios'

// 개발: VITE_API_BASE_URL 미설정 → Vite 프록시 사용 (vite.config.js: /api → localhost:8000)
// 운영: Vercel Dashboard > Settings > Environment Variables 에서 VITE_API_BASE_URL 설정
const api = axios.create({
  baseURL: import.meta.env.VITE_API_BASE_URL || '',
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
