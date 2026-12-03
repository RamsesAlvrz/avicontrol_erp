import { useEffect, useState } from 'react'
import api from '../api'
import ProductoCard from '../components/ProductoCard'

// ==========================================================
// ProductosPage — catálogo de la tienda de huevos AviControl (B2C)
// Laboratorio 14 - Parte 1, Ejercicio 7
//
// Ruta de React: /productos
// Datos desde la API: GET /api/productos/ (con ?search= para buscar)
// Recorrido: useEffect -> api.get -> router -> ProductoViewSet -> ProductoSerializer
//            -> modelo Producto -> SQLite -> JSON 200 -> setProductos -> nuevo render
// ==========================================================
function ProductosPage() {
  const [productos, setProductos] = useState([])
  const [buscar, setBuscar] = useState('')
  const [cargando, setCargando] = useState(true)
  const [error, setError] = useState('')

  useEffect(() => {
    let activo = true // evita guardar una respuesta vieja si la búsqueda cambió

    async function cargarProductos() {
      setCargando(true)
      setError('')
      try {
        const params = buscar.trim() ? { search: buscar.trim() } : {}
        const respuesta = await api.get('/productos/', { params })
        if (activo) setProductos(respuesta.data)
      } catch (err) {
        console.error('No se pudo cargar el catálogo:', err)
        if (activo) setError('No se pudo cargar el catálogo. Revisa que Django esté encendido.')
      } finally {
        if (activo) setCargando(false)
      }
    }

    cargarProductos()
    return () => { activo = false } // limpieza del efecto
  }, [buscar])

  return (
    <div className="contenedor-principal">
      <header className="encabezado-app">
        <h1>Tienda de huevos AviControl</h1>
        <p>Laboratorio 14 — Catálogo desde la API de Django (GET /api/productos/)</p>
      </header>

      <input
        className="buscador"
        type="search"
        placeholder="Buscar por nombre o categoría (ej. extra, paquete)..."
        value={buscar}
        onChange={(e) => setBuscar(e.target.value)}
      />

      {/* Tres estados: cargando, error y lista vacía; nunca una pantalla en blanco */}
      {cargando && <p role="status">Cargando productos...</p>}
      {!cargando && error && <p className="error-form" role="alert">{error}</p>}
      {!cargando && !error && productos.length === 0 && (
        <p className="mensaje-vacio">No hay productos que coincidan.</p>
      )}
      {!cargando && !error && productos.length > 0 && (
        <div className="grid-cards">
          {productos.map((producto) => (
            <ProductoCard key={producto.id} producto={producto} />
          ))}
        </div>
      )}
    </div>
  )
}

export default ProductosPage
