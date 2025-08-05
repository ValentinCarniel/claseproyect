


class productos:
    def __init__(self, nombre:str, cantidad:int, precio:float):
        if not nombre:
            raise ValueError("El nombre del producto no puede estar vacío.")
        if cantidad <= 0:
            raise ValueError("La cantidad debe ser mayor a cero.")
        if precio <= 0:
            raise ValueError("El precio debe ser mayor a cero.")

        self.nombre = nombre
        self.cantidad = cantidad
        self.precio = precio

def pedir_datos_producto():
    try:
        nombre = input("\n Ingrese el nombre del producto:  ")
        cantidad = int(input("Ingrese la cantidad:  "))
        precio = float(input("Ingrese el precio: "))

        producto = productos(nombre, cantidad, precio)
        print(f"Producto creado: {producto.nombre}, Cantidad: {producto.cantidad}, Precio: {producto.precio}")
        return producto

    except ValueError as e:
        print(f"Error: {e}")
        return e


nuevo_producto = pedir_datos_producto()

