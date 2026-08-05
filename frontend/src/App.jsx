import { Routes, Route } from 'react-router-dom'
import Home from './Home.jsx'
import AuthForm from './AuthForm.jsx'

function App() {
  return (
    <Routes>
      <Route path="/" element={<Home />} />
      <Route path="/login" element={<AuthForm />} />
    </Routes>
  )
}

export default App