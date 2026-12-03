// ==========================================================
// Mapa de rutas de AviControl ERP (Laboratorio 13)
//
// Relaciona cada recurso con:
//   - api:    la ruta de la API de Django (devuelve JSON; la usa Axios).
//   - react:  la ruta de la pantalla en el navegador (la dibuja React).
//   - pagina: el archivo de src/pages que mostrará esa pantalla.
//
// Por ahora es documentación ejecutable: las rutas de React se conectarán
// con un enrutador en la Semana 15 y los endpoints nuevos se crean en la
// Semana 14. Los marcados con existe: true ya funcionan desde el Lab 08/12.
// ==========================================================

// Parte 1: tienda en línea simple de huevos AviControl (B2C)
export const rutasTienda = [
  { recurso: 'Productos (huevos)', api: '/api/productos/', react: '/productos', pagina: 'ProductosPage.jsx', existe: false },
  { recurso: 'Detalle de producto', api: '/api/productos/{id}/', react: '/productos/:id', pagina: 'ProductosPage.jsx', existe: false },
  { recurso: 'Carrito', api: null, react: '/carrito', pagina: 'CarritoPage.jsx', existe: false },
  { recurso: 'Pedidos', api: '/api/pedidos/', react: '/pedidos', pagina: 'MisPedidosPage.jsx', existe: false },
]

// Parte 2: proyecto integrador, comercio B2B de AviControl ERP
export const rutasAviControl = [
  { recurso: 'Catálogo mayorista (jabas)', api: '/api/productos-avicolas/', react: '/catalogo', pagina: 'CatalogoMayoristaPage.jsx', existe: false },
  { recurso: 'Carrito del cliente', api: null, react: '/carrito', pagina: 'CarritoPage.jsx', existe: false },
  { recurso: 'Confirmar pedido', api: '/api/ordenes/', react: '/checkout', pagina: 'CheckoutPage.jsx', existe: false },
  { recurso: 'Mis pedidos', api: '/api/ordenes/?cliente={id}', react: '/mis-pedidos', pagina: 'MisPedidosPage.jsx', existe: false },
  { recurso: 'Inicio de sesión', api: '/api/token/', react: '/login', pagina: 'LoginPage.jsx', existe: false },
  { recurso: 'Órdenes de venta (panel)', api: '/api/ordenes/', react: '/panel/ordenes', pagina: 'PanelOrdenesPage.jsx', existe: true },
  { recurso: 'Clientes (panel)', api: '/api/clientes/', react: '/panel/clientes', pagina: 'PanelClientesPage.jsx', existe: false },
  { recurso: 'Despachos (panel)', api: '/api/despachos/', react: '/panel/despachos', pagina: 'PanelDespachosPage.jsx', existe: false },
  { recurso: 'Lotes (panel)', api: '/api/lotes/', react: '/panel/lotes', pagina: '../components/PanelLotes.jsx', existe: true },
]
