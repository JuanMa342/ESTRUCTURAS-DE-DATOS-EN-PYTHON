#------------------------------------
# TIPOS DE DATOS SECUENCIA / COLECCION
#------------------------------------

# - list (lista) [Coleccion ordenada y mutable, osea que puede cambiar de valor las componentes]
lista = [1,2,3,4]

# - tuple (tupla) [Coleccion ordenada pero inmutable, osea que no pueden cambiar de valor sus componentes]
tupla = (1,2,3,4)

# - range (rango) [Secuencia inmutable de numeros]
rango = range(0,10)

#------------------------------------
# TIPOS DE DATOS DE MAPEO (MAPPING TYPE)
#------------------------------------

# - dict (diccionario) [Coleccion no ordenada de pares clave-valor]
diccionario= {
    "nombre" : "Sergie Code" ,
    "edad" : 34 ,
    "tecnologias" : ["Python" , "Javascrypt"]
}

#------------------------------------
# TIPOS DE DATO CONJUNTO
#------------------------------------

# - set (conjunto) [Coleccion no ordenada y mutable de elementos unicos]
conjunto = {1,2,3,4}
# Si yo tengo una lista con datos repetidos y necesito purgarla y dejar los datos solamente 1 vez, puedo utilizar el comendo "set".

#------------------------------------
# TIPOS DE DATO NONE O NULO
#------------------------------------

# NoneType (nulo) [Representa la ausencia de valor o la no definicion]
nulo = None
# Es un tipo de dato Nuleado o None

#------------------------------------
# STRING (CADENA DE CARACTERES)
#------------------------------------

string_comillas_simples = 'Hola, mundo!'

string_comillas_dobles = "Hola, mundo!"

string_comillas_triples = '''Este texto puede ser
multilinea'''

string_comillas_triples2 = """Tambien se pueden
utilizar multiples lineas"""