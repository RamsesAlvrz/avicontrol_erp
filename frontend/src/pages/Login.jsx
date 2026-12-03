import { useState } from 'react'
import api, { guardarToken } from '../api'

// ==========================================================
// Login — inicio de sesión del panel (Laboratorio 15, Ejercicios 7 y 13)
// 1. POST /api/login/ con usuario y contraseña -> Django verifica el hash y devuelve {token}
// 2. Se guarda el token (localStorage) y el interceptor de api.js lo envía en cada petición
// 3. GET /api/me/ devuelve el perfil (administrador, operador o cliente) para la interfaz
// La contraseña nunca se guarda en el navegador: solo viaja en esta petición.
// ==========================================================
function Login({ onIngresar }) {
  const [usuario, setUsuario] = useState('')
  const [clave, setClave] = useState('')
  const [error, setError] = useState('')
  const [enviando, setEnviando] = useState(false)

  async function ingresar(e) {
    e.preventDefault()
    if (!usuario.trim() || !clave) {
      setError('Escribe tu usuario y tu contraseña.')
      return
    }
    setEnviando(true)
    setError('')
    try {
      const { data } = await api.post('/login/', { username: usuario.trim(), password: clave })
      guardarToken(data.token)
      const perfil = await api.get('/me/') // ya viaja con el token
      onIngresar(perfil.data)
    } catch (err) {
      setError(err.response?.status === 400
        ? 'Usuario o contraseña incorrectos.'
        : 'No se pudo conectar con el servidor.')
    } finally {
      setClave('') // la contraseña no se conserva en el estado
      setEnviando(false)
    }
  }

  return (
    <div className="contenedor-principal login">
      <header className="encabezado-app">
        <h1>AviControl ERP</h1>
        <p>Inicia sesión para usar el panel</p>
      </header>
      <form className="formulario" onSubmit={ingresar} noValidate>
        <label htmlFor="login-usuario">Usuario</label>
        <input id="login-usuario" autoComplete="username" value={usuario} onChange={(e) => setUsuario(e.target.value)} />
        <label htmlFor="login-clave">Contraseña</label>
        <input id="login-clave" type="password" autoComplete="current-password" value={clave} onChange={(e) => setClave(e.target.value)} />
        <button type="submit" disabled={enviando}>{enviando ? 'Ingresando...' : 'Ingresar'}</button>
        {error && <p className="error-form" role="alert">{error}</p>}
      </form>
    </div>
  )
}

export default Login
