// ==========================================================
// ProductoCard — tarjeta de UN producto de la tienda de huevos AviControl
// Laboratorio 14 - Parte 1, Ejercicio 7
//
// Solo recibe datos por props y los dibuja: no guarda estado ni llama a la API.
// Props: producto (objeto que devuelve GET /api/productos/)
// ==========================================================
function ProductoCard({ producto }) {
  const agotado = producto.stock === 0 || !producto.activo

  return (
    <div className="card-item">
      <span className="badge-ok">{producto.categoria_nombre}</span>
      <h3>{producto.nombre}</h3>
      {/* La API entrega el precio como texto ("18.50"): se convierte con Number() */}
      <p><strong>Precio:</strong> S/ {Number(producto.precio).toFixed(2)}</p>
      <p><strong>Stock:</strong> {producto.stock} unidades</p>
      {agotado && <p className="error-form">No disponible</p>}
    </div>
  )
}

export default ProductoCard
