class Producto:
    def __init__(self, nombre, categoria, precio):
        self.nombre = nombre
        self.categoria = categoria
        self.precio = precio

    def mostar_informacion(self):

         return f"Nombre: {self.nombre} | Categoria: {self.categoria}"
    
    def __str__(self):

         return f"{self.nombre} - {self.categoria} - {self.precio}"