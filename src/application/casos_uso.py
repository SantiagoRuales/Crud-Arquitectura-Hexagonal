from src.domain.puertos import RepositorioImagenProducto, RepositorioProducto


def listar_productos(repositorio: RepositorioProducto):
  return repositorio.leer_productos()


def obtener_producto(repositorio: RepositorioProducto, id_producto):
  return repositorio.obtener_producto(id_producto)


def crear_producto(repositorio: RepositorioProducto, producto, marca, precio):
  repositorio.crear_producto(producto, marca, precio)


def actualizar_producto(repositorio: RepositorioProducto, id_producto, producto, marca, precio):
  repositorio.actualizar_producto(id_producto, producto, marca, precio)


def eliminar_producto(repositorio: RepositorioProducto, id_producto):
  repositorio.eliminar_producto(id_producto)


def existe_producto(repositorio: RepositorioProducto, producto, marca):
  return repositorio.existe_producto(producto, marca)


def listar_imagenes(repositorio: RepositorioImagenProducto):
  return repositorio.leer_imagenes()


def obtener_imagen(repositorio: RepositorioImagenProducto, producto):
  return repositorio.obtener_imagen(producto)


def crear_imagen(repositorio: RepositorioImagenProducto, producto, descripcion, url):
  repositorio.crear_imagen(producto, descripcion, url)


def actualizar_imagen(repositorio: RepositorioImagenProducto, producto, nuevo_producto, descripcion, url):
  repositorio.actualizar_imagen(producto, nuevo_producto, descripcion, url)


def eliminar_imagen(repositorio: RepositorioImagenProducto, producto):
  repositorio.eliminar_imagen(producto)


def existe_imagen(repositorio: RepositorioImagenProducto, producto):
  return repositorio.existe_imagen(producto)
