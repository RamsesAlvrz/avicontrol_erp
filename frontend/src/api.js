import axios from 'axios'

// ==========================================================
// Instancia única de Axios para hablar con la API de Django (Labs 12-15).
// - baseURL: la dirección de la API se escribe una sola vez.
// - timeout: si Django no responde en 10 s, la petición falla y la pantalla muestra error.
// ==========================================================
const api = axios.create({
  baseURL: 'http://127.0.0.1:8000/api',
  timeout: 10000,
})

// Lab 15: dónde se guarda el token de sesión en el navegador.
export const CLAVE_TOKEN = 'avicontrol_token'

export function obtenerToken() {
  try { return localStorage.getItem(CLAVE_TOKEN) } catch { return null }
}
export function guardarToken(token) {
  try { localStorage.setItem(CLAVE_TOKEN, token) } catch { /* almacenamiento no disponible */ }
}
export function borrarToken() {
  try { localStorage.removeItem(CLAVE_TOKEN) } catch { /* almacenamiento no disponible */ }
}

// Interceptor de PETICIÓN: agrega "Authorization: Token <clave>" a cada solicitud.
api.interceptors.request.use((config) => {
  const token = obtenerToken()
  if (token) config.headers.Authorization = `Token ${token}`
  return config
})

// Interceptor de RESPUESTA: si Django responde 401 (token ausente, inválido o borrado),
// se borra el token y se avisa a App para que vuelva a mostrar el login.
api.interceptors.response.use(
  (respuesta) => respuesta,
  (error) => {
    if (error.response?.status === 401 && obtenerToken()) {
      borrarToken()
      window.dispatchEvent(new Event('sesion-expirada'))
    }
    return Promise.reject(error)
  },
)

export default api
