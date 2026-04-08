from flask import Blueprint, render_template, request, redirect, url_for, flash

from src.application.casos_uso import (
  listar_productos, obtener_producto, crear_producto,
  actualizar_producto, eliminar_producto, existe_producto,
  listar_imagenes, obtener_imagen, crear_imagen,
  actualizar_imagen, eliminar_imagen, existe_imagen
)
from src.domain.puertos import RepositorioImagenProducto, RepositorioProducto


def crear_blueprint_productos(
  repositorio_producto: RepositorioProducto,
  repositorio_imagen: RepositorioImagenProducto,
):
  productos_c = Blueprint(
    'productos_c', __name__, template_folder='../templates'
  )

  # ---- PRODUCTOS (MySQL) ----

  @productos_c.route("/productos")
  def obtener_productos():
    data = listar_productos(repositorio_producto)
    return render_template("productos.html", data=data)

  @productos_c.route("/productos/crear", methods=["GET", "POST"])
  def crear_producto_view():
    if request.method == "POST":
      producto = request.form["producto"].strip()
      marca = request.form["marca"].strip()
      precio = request.form["precio"].strip()

      if not producto or not marca or not precio:
        flash("Todos los campos son obligatorios.", "danger")
        return render_template("producto_form.html", accion="Crear")

      try:
        precio = float(precio)
        if precio < 0:
          raise ValueError
      except ValueError:
        flash("El precio debe ser un número positivo válido.", "danger")
        return render_template("producto_form.html", accion="Crear")

      if existe_producto(repositorio_producto, producto, marca):
        flash("Ya existe un producto con ese nombre y marca.", "danger")
        return render_template("producto_form.html", accion="Crear")

      crear_producto(repositorio_producto, producto, marca, precio)
      flash("Producto creado exitosamente.", "success")
      return redirect(url_for("productos_c.obtener_productos"))
    return render_template("producto_form.html", accion="Crear")

  @productos_c.route("/productos/editar/<int:id_producto>", methods=["GET", "POST"])
  def editar_producto_view(id_producto):
    if request.method == "POST":
      producto = request.form["producto"].strip()
      marca = request.form["marca"].strip()
      precio = request.form["precio"].strip()

      if not producto or not marca or not precio:
        flash("Todos los campos son obligatorios.", "danger")
        dato = obtener_producto(repositorio_producto, id_producto)
        return render_template("producto_form.html", accion="Editar", dato=dato)

      try:
        precio = float(precio)
        if precio < 0:
          raise ValueError
      except ValueError:
        flash("El precio debe ser un número positivo válido.", "danger")
        dato = obtener_producto(repositorio_producto, id_producto)
        return render_template("producto_form.html", accion="Editar", dato=dato)

      actualizar_producto(repositorio_producto, id_producto, producto, marca, precio)
      flash("Producto actualizado exitosamente.", "success")
      return redirect(url_for("productos_c.obtener_productos"))
    dato = obtener_producto(repositorio_producto, id_producto)
    return render_template("producto_form.html", accion="Editar", dato=dato)

  @productos_c.route("/productos/eliminar/<int:id_producto>", methods=["POST"])
  def eliminar_producto_view(id_producto):
    eliminar_producto(repositorio_producto, id_producto)
    flash("Producto eliminado exitosamente.", "success")
    return redirect(url_for("productos_c.obtener_productos"))

  # ---- IMAGENES (MongoDB) ----

  @productos_c.route("/imagenes_productos")
  def obtener_imagenes():
    data2 = listar_imagenes(repositorio_imagen)
    return render_template("imagenes_productos.html", data2=data2)

  @productos_c.route("/imagenes_productos/crear", methods=["GET", "POST"])
  def crear_imagen_view():
    if request.method == "POST":
      producto = request.form["producto"].strip()
      descripcion = request.form["descripcion"].strip()
      url = request.form["url"].strip()

      if not producto or not descripcion or not url:
        flash("Todos los campos son obligatorios.", "danger")
        return render_template("imagen_form.html", accion="Crear")

      if existe_imagen(repositorio_imagen, producto):
        flash("Ya existe una imagen para ese producto.", "danger")
        return render_template("imagen_form.html", accion="Crear")

      crear_imagen(repositorio_imagen, producto, descripcion, url)
      flash("Imagen creada exitosamente.", "success")
      return redirect(url_for("productos_c.obtener_imagenes"))
    return render_template("imagen_form.html", accion="Crear")

  @productos_c.route("/imagenes_productos/editar/<producto>", methods=["GET", "POST"])
  def editar_imagen_view(producto):
    if request.method == "POST":
      nuevo_producto = request.form["producto"].strip()
      descripcion = request.form["descripcion"].strip()
      url = request.form["url"].strip()

      if not nuevo_producto or not descripcion or not url:
        flash("Todos los campos son obligatorios.", "danger")
        dato = obtener_imagen(repositorio_imagen, producto)
        return render_template("imagen_form.html", accion="Editar", dato=dato)

      actualizar_imagen(repositorio_imagen, producto, nuevo_producto, descripcion, url)
      flash("Imagen actualizada exitosamente.", "success")
      return redirect(url_for("productos_c.obtener_imagenes"))
    dato = obtener_imagen(repositorio_imagen, producto)
    return render_template("imagen_form.html", accion="Editar", dato=dato)

  @productos_c.route("/imagenes_productos/eliminar/<producto>", methods=["POST"])
  def eliminar_imagen_view(producto):
    eliminar_imagen(repositorio_imagen, producto)
    flash("Imagen eliminada exitosamente.", "success")
    return redirect(url_for("productos_c.obtener_imagenes"))

  return productos_c






