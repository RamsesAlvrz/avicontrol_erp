import { useEffect, useState } from 'react'
import api from '../api'

// ==========================================================
// OrdenDetallePage — detalle de una orden de venta (Laboratorio 14 - Parte 2)
// Ruta de React: /ordenes/:id   ·   API: GET /api/ordenes/{id}/
// Props: id (número de la orden), onVolver (vuelve al listado)
// Desde aquí se puede registrar el pago simulado: POST /api/ordenes/{id}/pagar/
// ==========================================================
function OrdenDetallePage({ id, onVolver }) {
  const [orden, setOrden] = useState(null)
  const [cargando, setCargando] = useState(true)
  const [error, setError] = useState('')
  const [mensaje, setMensaje] = useState('')

  useEffect(() => {
    let activo = true
    async function cargarOrden() {
      setCargando(true)
      try {
        const respuesta = await api.get(`/ordenes/${id}/`)
        if (activo) setOrden(respuesta.data)
      } catch (err) {
        if (activo) setError(err.response?.status === 404 ? 'La orden no existe (404).' : 'No se pudo cargar la orden.')
      } finally {
        if (activo) setCargando(false)
      }
    }
    cargarOrden()
    return () => { activo = false }
  }, [id])

  async function registrarPago() {
    try {
      const respuesta = await api.post(`/ordenes/${id}/pagar/`, { metodo: 'YAPE' })
      setOrden(respuesta.data) // el servidor devuelve la orden con estado PAGADO y su pago
      setMensaje('Pago simulado registrado. La orden pasó a PAGADO.')
    } catch (err) {
      setMensaje(err.response?.data?.detalle || 'No se pudo registrar el pago.')
    }
  }

  return (
    <div className="contenedor-principal">
      <button type="button" className="boton-secundario" onClick={onVolver}>← Volver al listado</button>
      <p className="nota">Ruta: /ordenes/{id}</p>
      {cargando && <p role="status">Cargando orden...</p>}
      {!cargando && error && <p className="error-form" role="alert">{error}</p>}
      {!cargando && orden && (
        <>
          <header className="encabezado-app">
            <h1>Orden {orden.numero}</h1>
            <p>{orden.cliente_razon_social} · RUC {orden.cliente_ruc} · Estado: <strong>{orden.estado}</strong></p>
            {orden.observacion && <p className="nota">Observación: {orden.observacion}</p>}
          </header>
          <table className="tabla-panel">
            <thead><tr><th>Producto</th><th>Jabas</th><th>Precio por jaba</th><th>Subtotal</th></tr></thead>
            <tbody>
              {orden.detalles.map((d) => (
                <tr key={d.id}>
                  <td>{d.producto_descripcion}</td>
                  <td>{d.cantidad_jabas}</td>
                  <td>S/ {Number(d.precio_unitario).toFixed(2)}</td>
                  <td>S/ {Number(d.subtotal).toFixed(2)}</td>
                </tr>
              ))}
            </tbody>
          </table>
          <p className="carrito-total">Total (calculado por Django): S/ {Number(orden.total).toFixed(2)}</p>
          {orden.pagos.map((p) => (
            <p key={p.id} className="aviso">Pago {p.metodo} · S/ {Number(p.monto).toFixed(2)} · Ref. {p.referencia}</p>
          ))}
          {orden.estado === 'PENDIENTE' && (
            <button type="button" onClick={registrarPago}>Registrar pago simulado</button>
          )}
          {mensaje && <p className="aviso" role="status">{mensaje}</p>}
        </>
      )}
    </div>
  )
}

export default OrdenDetallePage
