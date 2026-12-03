import { useEffect, useState } from 'react'
import api from '../api'
import OrdenFila from '../components/OrdenFila'
import OrdenDetallePage from './OrdenDetallePage'

// ==========================================================
// PanelOrdenesPage — listado de órdenes de venta B2B (entidad principal)
// Laboratorio 14 - Parte 2, Ejercicio 12
//
// Ruta de React: /panel/ordenes  ·  Detalle: /ordenes/:id
// API: GET /api/ordenes/?search=...&estado=...
// Navegación con ESTADO LOCAL: si ordenId tiene valor se muestra el detalle;
// si es null se muestra el listado (aún no se usa un enrutador).
// Lab 15: recibe el perfil del usuario; el botón Eliminar solo se muestra al
// administrador, pero quien realmente lo impide es el permiso del ViewSet (403).
// ==========================================================
const ESTADOS = ['PENDIENTE', 'PAGADO', 'EN_RUTA', 'ENTREGADO', 'CANCELADO']

function PanelOrdenesPage({ perfil }) {
  const [ordenes, setOrdenes] = useState([])
  const [buscar, setBuscar] = useState('')
  const [estado, setEstado] = useState('')
  const [cargando, setCargando] = useState(true)
  const [error, setError] = useState('')
  const [ordenId, setOrdenId] = useState(null) // "ruta" actual: null = listado, número = detalle
  const [aviso, setAviso] = useState('')
  const esAdministrador = perfil === 'administrador'

  async function eliminarOrden(orden) {
    if (!window.confirm(`¿Eliminar la orden ${orden.numero}?`)) return
    try {
      await api.delete(`/ordenes/${orden.id}/`) // 204: se quita de la lista con filter()
      setOrdenes((actuales) => actuales.filter((o) => o.id !== orden.id))
      setAviso(`Orden ${orden.numero} eliminada.`)
    } catch (err) {
      const codigo = err.response?.status
      setAviso(codigo === 403 ? 'No tienes permiso para eliminar (403).'
        : err.response?.data?.detalle || 'No se pudo eliminar la orden.')
    }
  }

  useEffect(() => {
    if (ordenId !== null) return undefined // en el detalle no se recarga el listado
    let activo = true
    async function cargarOrdenes() {
      setCargando(true)
      setError('')
      try {
        const params = {}
        if (buscar.trim()) params.search = buscar.trim()
        if (estado) params.estado = estado
        const respuesta = await api.get('/ordenes/', { params })
        if (activo) setOrdenes(respuesta.data)
      } catch (err) {
        console.error('Error al consultar órdenes:', err)
        if (activo) setError('No se pudo cargar la lista de órdenes. Revisa que Django esté encendido.')
      } finally {
        if (activo) setCargando(false)
      }
    }
    cargarOrdenes()
    return () => { activo = false }
  }, [buscar, estado, ordenId])

  // Pantalla de detalle: /ordenes/:id
  if (ordenId !== null) {
    return <OrdenDetallePage id={ordenId} onVolver={() => setOrdenId(null)} />
  }

  return (
    <div className="contenedor-principal">
      <header className="encabezado-app">
        <h1>AviControl ERP — Órdenes de venta</h1>
        <p>Laboratorio 14 — Ventas B2B de jabas de huevo desde la API (GET /api/ordenes/)</p>
      </header>

      <div className="filtros-panel">
        <input className="buscador" type="search" placeholder="Buscar por número, cliente o RUC..."
          value={buscar} onChange={(e) => setBuscar(e.target.value)} />
        <select value={estado} onChange={(e) => setEstado(e.target.value)}>
          <option value="">Todos los estados</option>
          {ESTADOS.map((e) => <option key={e} value={e}>{e}</option>)}
        </select>
      </div>

      {aviso && <p className="aviso" role="status">{aviso}</p>}
      {cargando && <p role="status">Cargando órdenes...</p>}
      {!cargando && error && <p className="error-form" role="alert">{error}</p>}
      {!cargando && !error && ordenes.length === 0 && <p className="mensaje-vacio">No hay órdenes que coincidan.</p>}
      {!cargando && !error && ordenes.length > 0 && (
        <table className="tabla-panel">
          <thead>
            <tr><th>Número</th><th>Cliente</th><th>Fecha</th><th>Estado</th><th>Total</th><th>Acciones</th></tr>
          </thead>
          <tbody>
            {ordenes.map((orden) => (
              <OrdenFila key={orden.id} orden={orden} onVerDetalle={setOrdenId}
                puedeEliminar={esAdministrador} onEliminar={eliminarOrden} />
            ))}
          </tbody>
        </table>
      )}
    </div>
  )
}

export default PanelOrdenesPage
