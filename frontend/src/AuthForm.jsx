import { useState } from 'react'
import { useAuth } from './Auth.jsx'
import { useNavigate } from 'react-router-dom'
import './index.css'

function AuthForm() {
    const [isRegister, setIsRegister] = useState(false)
    const [username, setUsername] = useState('')
    const [email, setEmail] = useState('')
    const [password, setPassword] = useState('')
    const [error, setError] = useState('')
    const { login } = useAuth()
    const navigate = useNavigate()
    const handleSubmit = async (e) => {
        e.preventDefault()
        setError('')
        let url
        let body
        if (isRegister) {
            url = '/api/register'
        } else {
            url = '/api/login'
        }

        if (isRegister) {
            body = { username, email, password }
        } else {
            body = { email, password }
        }

        try {
            const ret = await fetch(`http://localhost:8000${url}`, {
                method: 'POST',
                headers: { 'Content-Type': 'application/json' },
                body: JSON.stringify(body)
            })

            const data = await ret.json()
            if (!ret.ok) {
                throw new Error(data.detail || "Error")
            }

            login(data.token, data.username)
            navigate('/')

        } catch (err) {
            setError(err.message)
        }
    }

return (
    <div className="login_page">
        <form onSubmit={handleSubmit} className="auth_form">
            
            <div className="auth_header">
                <h2>{isRegister ? 'Create an Account' : 'Login'}</h2>
            </div>

            <div className="auth_inputs">
                {isRegister && (
                    <div className="login_body">
                        <input
                            placeholder="Username"
                            value={username}
                            onChange={e => setUsername(e.target.value)}
                            required
                        />
                    </div>
                )}

                <div className="login_body">
                    <input
                        type="email"
                        placeholder="Email"
                        value={email}
                        onChange={e => setEmail(e.target.value)}
                        required
                    />
                </div>

                <div className="login_body">
                    <input
                        type="password"
                        placeholder="Password"
                        value={password}
                        onChange={e => setPassword(e.target.value)}
                        required
                    />
                </div>
            </div>


            {error && (
                <div className="error_container">
                    <p className="auth_error"> {error} </p>
                </div>
            )}

            <div className="auth_actions">
                <button type="submit" className="submit_btn">
                    {isRegister ? 'Register' : 'Login'}
                </button>

                <p className="auth_switch" onClick={() => setIsRegister(!isRegister)}>
                    {isRegister ? 'Already have an Account? Login' : 'You dont have an Account? Register'}
                </p>
            </div>

            </form>
        </div>
    )
}
export default AuthForm