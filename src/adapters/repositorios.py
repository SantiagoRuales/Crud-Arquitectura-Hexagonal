from src.config.mongo_connection import get_mongo_connection
from src.config.mysql_connection import get_mysql_connection


class ProductoMysql:

  @staticmethod
  def leer_productos():
    connection = get_mysql_connection()
    with connection.cursor() as cursor:
      cursor.execute("SELECT * FROM producto AS p")
      datos = cursor.fetchall()
      connection.close()

    return datos

  @staticmethod
  def obtener_producto(id_producto):
    connection = get_mysql_connection()
    with connection.cursor() as cursor:
      cursor.execute("SELECT * FROM producto WHERE idproducto = %s", (id_producto,))
      dato = cursor.fetchone()
      connection.close()

    return dato

  @staticmethod
  def crear_producto(producto, marca, precio):
    connection = get_mysql_connection()
    with connection.cursor() as cursor:
      cursor.execute(
        "INSERT INTO producto (producto, marca, precio) VALUES (%s, %s, %s)",
        (producto, marca, precio)
      )
      connection.commit()
      connection.close()

  @staticmethod
  def actualizar_producto(id_producto, producto, marca, precio):
    connection = get_mysql_connection()
    with connection.cursor() as cursor:
      cursor.execute(
        "UPDATE producto SET producto = %s, marca = %s, precio = %s WHERE idproducto = %s",
        (producto, marca, precio, id_producto)
      )
      connection.commit()
      connection.close()

  @staticmethod
  def eliminar_producto(id_producto):
    connection = get_mysql_connection()
    with connection.cursor() as cursor:
      cursor.execute("DELETE FROM producto WHERE idproducto = %s", (id_producto,))
      connection.commit()
      connection.close()

  @staticmethod
  def existe_producto(producto, marca):
    connection = get_mysql_connection()
    with connection.cursor() as cursor:
      cursor.execute(
        "SELECT COUNT(*) AS total FROM producto WHERE producto = %s AND marca = %s",
        (producto, marca)
      )
      resultado = cursor.fetchone()
      connection.close()
    return resultado["total"] > 0


class ImagenProductoMongo:

  @staticmethod
  def leer_imagenes():
    db = get_mongo_connection()
    imagenes = list(db.producto.aggregate([
      {
        "$project": {
          "_id": 0
        }
      }
    ]))

    return imagenes

  @staticmethod
  def obtener_imagen(producto):
    db = get_mongo_connection()
    imagen = db.producto.find_one({"producto": producto}, {"_id": 0})
    return imagen

  @staticmethod
  def crear_imagen(producto, descripcion, url):
    db = get_mongo_connection()
    db.producto.insert_one({
      "producto": producto,
      "descripcion": descripcion,
      "url": url
    })

  @staticmethod
  def actualizar_imagen(producto, nuevo_producto, descripcion, url):
    db = get_mongo_connection()
    db.producto.update_one(
      {"producto": producto},
      {"$set": {"producto": nuevo_producto, "descripcion": descripcion, "url": url}}
    )

  @staticmethod
  def eliminar_imagen(producto):
    db = get_mongo_connection()
    db.producto.delete_one({"producto": producto})

  @staticmethod
  def existe_imagen(producto):
    db = get_mongo_connection()
    return db.producto.find_one({"producto": producto}) is not None
