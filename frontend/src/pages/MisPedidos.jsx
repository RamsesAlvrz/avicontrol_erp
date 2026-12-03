import { useEffect, useState } from 'react'
import api from '../api'

// ==========================================================
// MisPedidos — pedidos del usuario autenticado (Laboratorio 15 - Parte 1, Ejercicio 7)
// GET /api/pedidos/ con el token: Django filtra por cliente__usuario=request.user,
// así que cada cliente solo recibe SUS pedidos (el administrador recibe todos).
// ==========================================================
function MisPedidos({ usuario }) {
  const [pedidos, setPedidos] = useState([])
  const [cargando, setCargando] = useState(true)
  const [error, setError] = useState('')

  useEffect(() => {
    let activo = true
    api.get('/pedidos/')
      .then((r) => { if (activo) setPedidos(r.data) })
      .catch((err) => {
        if (activo) setError(err.response?.status === 401 ? 'Tu sesión expiró.' : 'No se pudieron cargar tus pedidos.')
      })
      .finally(() => { if (activo) setCargando(false) })
    return () => { activo = false }
  }, [])

  return (
    <div className="contenedor-principal">
      <header className="encabezado-app">
        <h1>Mis pedidos</h1>
        <p>Laboratorio 15 — Pedidos de {usuario.username} (GET /api/pedidos/ con token)</p>
      </header>
      {cargando && <p role="status">Cargando pedidos...</p>}
      {!cargando && error && <p className="error-form" role="alert">{error}</p>}
      {!cargando && !error && pedidos.length === 0 && <p className="mensaje-vacio">Todavía no tienes pedidos.</p>}
      {!cargando && !error && pedidos.length > 0 && (
        <table className="tabla-panel">
          <thead><tr><th>N.°</th><th>Cliente</th><th>Fecha</th><th>Estado</th><th>Total</th></tr></thead>
          <tbody>
            {pedidos.map((p) => (
              <tr key={p.id}>
                <td>{p.id}</td>
                <td>{p.cliente_nombre}</td>
                <td>{new Date(p.fecha).toLocaleDateString('es-PE')}</td>
                <td><span className={p.estado === 'PENDIENTE' ? 'badge-warn' : 'badge-ok'}>{p.estado}</span></td>
                <td>S/ {Number(p.total).toFixed(2)}</td>
              </tr>
            ))}
          </tbody>
        </table>
      )}
    </div>
  )
}

export default MisPedidos
