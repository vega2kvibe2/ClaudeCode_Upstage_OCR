import { BrowserRouter, Routes, Route } from 'react-router-dom'
import Navbar from './components/common/Navbar'
import Dashboard from './pages/Dashboard'
import Upload from './pages/Upload'
import ReceiptList from './pages/ReceiptList'
import ReceiptDetail from './pages/ReceiptDetail'
import Stats from './pages/Stats'

function App() {
  return (
    <BrowserRouter>
      <div className="min-h-screen bg-gray-100">
        <Navbar />
        <main className="max-w-6xl mx-auto px-4 sm:px-8 py-6">
          <Routes>
            <Route path="/"              element={<Dashboard />} />
            <Route path="/upload"        element={<Upload />} />
            <Route path="/receipts"      element={<ReceiptList />} />
            <Route path="/receipts/:id"  element={<ReceiptDetail />} />
            <Route path="/stats"         element={<Stats />} />
          </Routes>
        </main>
      </div>
    </BrowserRouter>
  )
}

export default App
