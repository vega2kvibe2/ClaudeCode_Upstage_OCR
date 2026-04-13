import { Link, useLocation } from 'react-router-dom'

const NAV_ITEMS = [
  { path: '/',         label: '대시보드' },
  { path: '/upload',   label: '영수증 업로드' },
  { path: '/receipts', label: '지출 내역' },
  { path: '/stats',    label: '통계 분석' },
]

export default function Navbar() {
  const { pathname } = useLocation()

  return (
    <nav className="bg-white border-b border-gray-200 shadow-sm">
      <div className="max-w-6xl mx-auto px-4 sm:px-8 py-3 flex items-center justify-between">
        <span className="text-xl font-bold text-primary-500">영수증 AI</span>
        <div className="flex gap-6">
          {NAV_ITEMS.map(({ path, label }) => (
            <Link
              key={path}
              to={path}
              className={`text-sm font-medium transition-colors ${
                pathname === path
                  ? 'text-primary-500'
                  : 'text-gray-600 hover:text-primary-500'
              }`}
            >
              {label}
            </Link>
          ))}
        </div>
      </div>
    </nav>
  )
}
