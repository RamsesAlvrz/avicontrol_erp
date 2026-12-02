import { useEffect, useState } from 'react'
import './App.css'
import Practica from './practica/Practica'
import ListaPractica from './practica/ListaPractica'
import PanelLotes from './components/PanelLotes'
import ProductosPage from './pages/ProductosPage'
import PanelOrdenesPage from './pages/PanelOrdenesPage'
import Login from './pages/Login'
import MisPedidos from './pages/MisPedidos'
import api, { borrarToken, obtenerToken } from './api'
import Tarjeta from './components/Tarjeta'
import ListaEquipos from './components/ListaEquipos'
import ListaOrdenes from './components/ListaOrdenes'
import ListaVeterinarios from './components/ListaVeterinarios'
import ListaPerfiles from './components/ListaPerfiles'
import ReporteVisitas from './components/ReporteVisitas'
import {
  equipamientosData,
  ordenesData,
  veterinariosData,
  perfilesSanitariosData,
  historialVisitasData,
} from './datos'

// Contenido del Laboratorio 10 (se conserva sin cambios)
function Laboratorio10() {
  return (
    <div className="contenedor-principal">
      <header className="encabezado-app">
        <h1>AviControl ERP</h1>
        <p>Laboratorio 10 — Componentes, estado y eventos con React</p>
      </header>

      <h2 className="titulo-parte">Parte 1 — Módulo compartido</h2>
      <Tarjeta titulo="Equipamiento de galpones">
        <ListaEquipos equiposIniciales={equipamientosData} />
      </Tarjeta>
      <Tarjeta titulo="Órdenes de venta y sus detalles (1:N)">
        <ListaOrdenes ordenes={ordenesData} />
      </Tarjeta>

      <h2 className="titulo-parte">Parte 2 — Sanidad y control veterinario</h2>
      <Tarjeta titulo="Directorio de veterinarios">
        <ListaVeterinarios veterinariosIniciales={veterinariosData} />
      </Tarjeta>
      <Tarjeta titulo="Perfiles sanitarios de lotes (1:1)">
        <ListaPerfiles perfiles={perfilesSanitariosData} />
      </Tarjeta>
      <Tarjeta titulo="Historial de visitas (N:M con modelo intermedio)">
        <ReporteVisitas historial={historialVisitasData} />
      </Tarjeta>
    </div>
  )
}

const VISTAS = {
  panel: 'Panel de Lotes (Lab 11 — Parte 2)',
  practica: 'Práctica Cafetería (Lab 11 — Parte 1)',
  lab10: 'Laboratorio 10',
  lab12: 'Equipamientos API (Lab 12)',
  tienda: 'Tienda de huevos (Lab 14 — Parte 1)',
  ordenes: 'Órdenes de venta (Lab 14 — Parte 2)',
  mispedidos: 'Mis pedidos (Lab 15)',
}

function App() {
  const [vista, setVista] = useState('ordenes')
  // Lab 15: sesión del usuario. null = sin sesión -> se muestra el Login.
  const [usuario, setUsuario] = useState(null)
  const [verificando, setVerificando] = useState(() => Boolean(obtenerToken()))

  // Al abrir la app, si hay un token guardado se valida con /api/me/ (si fue borrado, responde 401).
  useEffect(() => {
    if (!obtenerToken()) return
    api.get('/me/')
      .then((r) => setUsuario(r.data))
      .catch(() => setUsuario(null))
      .finally(() => setVerificando(false))
  }, [])

  // El interceptor de api.js avisa con este evento cuando la API responde 401.
  useEffect(() => {
    const alExpirar = () => setUsuario(null)
    window.addEventListener('sesion-expirada', alExpirar)
    return () => window.removeEventListener('sesion-expirada', alExpirar)
  }, [])

  async function cerrarSesion() {
    try { await api.post('/logout/') } catch { /* si falla, igual se limpia el navegador */ }
    borrarToken()
    setUsuario(null)
    setVista('ordenes')
  }

  if (verificando) return <p className="contenedor-principal">Verificando sesión...</p>
  if (!usuario) return <Login onIngresar={setUsuario} />

  return (
    <>
      <nav className="navegacion">
        {Object.entries(VISTAS).map(([clave, etiqueta]) => (
          <button
            key={clave}
            type="button"
            className={vista === clave ? 'activo' : ''}
            onClick={() => setVista(clave)}
          >
            {etiqueta}
          </button>
        ))}
        <span className="sesion">
          {usuario.username} · <strong>{usuario.perfil}</strong>
          <button type="button" className="boton-secundario" onClick={cerrarSesion}>Cerrar sesión</button>
        </span>
      </nav>

      {vista === 'panel' && <PanelLotes />}
      {vista === 'practica' && <Practica />}
      {vista === 'lab10' && <Laboratorio10 />}
      {vista === 'lab12' && <ListaPractica />}
      {vista === 'tienda' && <ProductosPage />}
      {vista === 'ordenes' && <PanelOrdenesPage perfil={usuario.perfil} />}
      {vista === 'mispedidos' && <MisPedidos usuario={usuario} />}
    </>
  )
}

export default App
