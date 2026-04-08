from typing import Protocol


class RepositorioProducto(Protocol):

  def leer_productos(self):
    ...

  def obtener_producto(self, id_producto):
    ...

  def crear_producto(self, producto, marca, precio):
    ...

  def actualizar_producto(self, id_producto, producto, marca, precio):
    ...

  def eliminar_producto(self, id_producto):
    ...

  def existe_producto(self, producto, marca):
    ...


class RepositorioImagenProducto(Protocol):

  def leer_imagenes(self):
    ...

  def obtener_imagen(self, producto):
    ...

  def crear_imagen(self, producto, descripcion, url):
    ...

  def actualizar_imagen(self, producto, nuevo_producto, descripcion, url):
    ...

  def eliminar_imagen(self, producto):
    ...

  def existe_imagen(self, producto):
    ...
