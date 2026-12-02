// ==========================================================
// OrdenFila — una fila del listado de órdenes (Laboratorio 14 - Parte 2)
// No llama a la API: solo avisa al padre con onVerDetalle(id).
// Props: orden (objeto de GET /api/ordenes/), onVerDetalle (función),
//        puedeEliminar (bool, Lab 15: solo administrador), onEliminar (función)
// ==========================================================
function OrdenFila({ orden, onVerDetalle, puedeEliminar, onEliminar }) {
  const pagada = orden.estado !== 'PENDIENTE' && orden.estado !== 'CANCELADO'
  return (
    <tr>
      <td><strong>{orden.numero}</strong></td>
      <td>{orden.cliente_razon_social}</td>
      <td>{new Date(orden.fecha).toLocaleDateString('es-PE')}</td>
      <td><span className={pagada ? 'badge-ok' : 'badge-warn'}>{orden.estado}</span></td>
      <td>S/ {Number(orden.total).toFixed(2)}</td>
      <td className="acciones">
        <button type="button" onClick={() => onVerDetalle(orden.id)}>Ver detalle</button>
        {/* Ocultar el botón es solo comodidad: el servidor igual responde 403 a quien no es administrador */}
        {puedeEliminar && orden.estado === 'PENDIENTE' && (
          <button type="button" className="boton-peligro" onClick={() => onEliminar(orden)}>Eliminar</button>
        )}
      </td>
    </tr>
  )
}

export default OrdenFila
