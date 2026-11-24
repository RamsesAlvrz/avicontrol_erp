import axios from 'axios'

// ==========================================================
// Instancia única de Axios para hablar con la API de Django.
// Creada en el Laboratorio 12 y reutilizada en el Laboratorio 13.
//
// - baseURL: la dirección de la API se escribe UNA sola vez. Los componentes
//   solo escriben el final de la ruta, por ejemplo api.get('/lotes/') →
//   GET http://127.0.0.1:8000/api/lotes/
// - timeout: si Django no responde en 10 segundos, la petición falla y la
//   pantalla puede mostrar su estado de error en lugar de quedarse cargando.
//
// Si el servidor cambia (otro puerto o un dominio en producción), solo se
// modifica este archivo.
// ==========================================================
const api = axios.create({
  baseURL: 'http://127.0.0.1:8000/api',
  timeout: 10000,
})

export default api
