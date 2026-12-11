albumes= {
    "AL001": ["tierra y mar", "los porteños","rock", 2018, "sonidosur", True],
    "AL002": ["noche eterna", "dark room", "metal", 2020, "nightlabel", False],
    "AL003": ["Pop hits 2026", "varios", "pop", 2026, "globalbeats", False],
    "AL004": ["alma latina", "c.reyes", "sala", 2019, "ritmovivo", True],
    "AL005": ["Jazz en casa", "the blue trio", "jazz", 2021, "bluenote", False],
    "AL006": ["electronica 5.0", "dj phantom", "electronica", 2023, "wavesound", False], 
}


catalogo= {
    "AL001": [9990, 8],
    "AL002": [11990, 0],
    "AL003": [7990, 15],
    "AL004": [9990, 4],
    "AL005": [13990, 2],
    "AL006": [8990, 7],
}


def menu():
    print("*****MENU PRNCIPAL*****")
    print("1. copias por genero ")
    print("2. busqueda de albumes por rango de precio")
    print("3. actualizar precio de album")
    print("4. agregar album")
    print("5. eliminar album") 
    print("6. salir")   



def leer_opcion():
     while True:
          try:
              opcion = int(input("Ingrese opcion: "))
              if 1 <= opcion <= 6:
                  return opcion
          except ValueError:
              pass
          print("Debe seleccionar una opcion valida")

def validar_texto(texto):
    return texto.strip() != ""

def validar_sn(valor):


def copias_genero():



def buscar_por_precio():
    resultado = []
    for codigo in 
