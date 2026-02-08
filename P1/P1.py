#Escribe el método que me permita leer de consola un número entero
#"c:/Users/HP/Desktop/INFORMATICA/ESTRUCTURA DE DATOS/PRACTICAS/PRACTICA 1/Practica1_JesusSanchez.py"
#Practica1_JesusSanchez.py


import random
import sys
import time

lista = ["amor","destino","misterio","aventura","sueños","pasion","secretos","libertad","tracion","esperanza"]
generos = ["Ciencia ficcion", "Misterio", "Fantasia"]

LIBRO = "libro "
NOMBRE = "nombre "
ISBN_ = "ISBN "
NUM_PAGINAS = "numero de paginas "
GENERO = "genero "
RETRASO = "retraso de devolucion "

lista_libros_creados = []

class Libro:
    def __init__(self, nombre, ISBN, num_paginas, genero, retraso_devolucion):
        self.nombre = nombre
        self.ISBN = ISBN
        self.num_paginas = num_paginas
        self.genero = genero
        self.retraso_devolucion = retraso_devolucion
        
    def imprimirLibro(self):
        print(NOMBRE + ": " + self.nombre)
        print(ISBN_ + ": " + str(self.ISBN))  
        print(NUM_PAGINAS + ": " + str(self.num_paginas))
        print(GENERO + ": " + self.genero)
        print(RETRASO + ": " + str(self.retraso_devolucion))
    
class Pila:
    def __init__(self):
        self.pila = []

        
    def push(self, item):
        self.pila.append(item)
        
    def pop(self):
        return self.pila.pop()
        
    def isEmpty(self):
        if(self.pila == []):
            return True
        else:
            return False
            
    def top(self):
        libro = self.pop()
        self.push(libro)
        return libro
        
    def size(self):
        return len(self.pila)
    


INICIO = "Ingrese la opcion que desee: \n"
INIT_SIMULACION = "Iniciando simulación..."
LIB_ORDENADO = "Libro ordenado"
LIB_DEVUELTO = "Libro devuelto"
CIERRE_BIBLIOTECA = "Cerrando biblioteca..."
COMIENZO_ORDENAR = "Comenzando a ordenar libros..."
FIN_SIMULACION = "Simulación finalizada"
OP1 = "(1) Devolver un libro a la pila de LibrosDevueltos\n"
OP2 = "(2) Ordenar un libro de LibrosDevueltos\n"
OP3 = "(3) Imprimir pila de libros devueltos\n"
OP4 = "(4) Imprimir una de las pilas de genero (1 , 2 o 3)\n"
OP5 = "(5) Ver informacion sobre el proximo libro a ordenar de LibrosDevueltos\n"
OP6 = "(6) Iniciar simulacion\n"
OP7 = "(7) Salir de la aplicacion\n"
AUTO_MANUAL = "Desea devolver el libro de forma manual (1) o automatica (2)?\n"
INGRESE_EL = "Ingrese el "
DESEA_DEV =  "del libro que desea devolver: \n"
PILA_ELEGIDAD = "Ingrese la pila que desea imprimir (1, 2 o 3)\n"
NOT_OP = "Error, opcion invalida, pruebe otra vez\n"
ISBN_ERRONEO = "El ISBN ingresado no es valido\n"
PILA_VACIA = "La pila esta vacia\n"
ALL_EMPTY = "Todas las pilas estan vacias\n"
GENERO_INVALIDO = "El genero ingresado no es valido\n"
LIBRO_NUMERO = "Libro numero " 
EVENTO = "Evento: "
CON_ISBN = " con ISBN: "
PILA_DEVUELTO = "Pila de libros devueltos: "
PILA_MISTERIO = "La pila de misterio: "
PILA_CIENCIA_FICCION = "La pila de ciencia ficcion: "
PILA_FANTASIA = "La pila de fantasia: "
DEVUELTO_ESTANTERIA = " ha sido devuelto a su estanteria"
VACIANDO_PILA = "Vaciando pilas..."

LibrosDevueltos = Pila()
PilaCienciaFiccion = Pila()
PilaMisterio = Pila()
PilaFantasia = Pila()


opcion = None
#libro = Libro()

#FUNCIONES CUERPO
#--------------------------------------------------------------------------------------------------
def crearLibrosImaginarios():
    
    nombre = generarNombre()
        #print(nombre)
    ISBN = generarISBN()
        #print(ISBN)
    num_paginas = generarPaginas()
        #print(num_paginas)
    genero = generarGenero()
        #print(genero)
    retraso = generarRetraso()
        #print(retraso)
    libro_generado = Libro(nombre, ISBN, num_paginas, genero, retraso)
    #print("Se ha devuelto " + str(i) + "libro(s)")
    return libro_generado

def concatenarOpciones():
    return OP1 + OP2 + OP3 + OP4 + OP5 + OP6 + OP7

def leerOpcion():
    opcion = None
    while(opcion == None): 
        
        try:
            opcion = int(input(INICIO + concatenarOpciones()))
            if(opcion < 0 or opcion > 7):   #CAMBIAR ESTO DE 0 A 1
                opcion = None
        except:
            print(NOT_OP)
            
    return opcion

def revisarNombre(nombre):
    cant = 0
    for i in range(len(lista_libros_creados)):
        if(nombre == lista_libros_creados[i]):
            cant += 1
    return cant

def generarNombre():
    nombre = ""
    #if(mat_libros_creados != False and )
    nombre += lista[random.randint(0,1)] + " y " + lista[random.randint(0,1)]   #CAMBIAR ESTO A "DE 0 A 9

    cant = revisarNombre(nombre)
    lista_libros_creados.append(nombre)
    if(cant > 0):
        nombre +="(" + str(cant) + ")"
    
    
    return nombre
    
def generarISBN():
    ISBN = random.randint(9780000000000,9799999999999)
    return ISBN

def generarPaginas():
    paginas = random.randint(100,1000)
    return paginas

def generarGenero():
    genero = random.randint(0,2)
    genero = generos[genero]
    return genero

def generarRetraso():
    prob = random.randint(1,2)
    retraso = 0
    if(prob == 2):
        retraso = random.randint(1,30)
    return retraso

def validarISBN(ISBN):
    try:
        ISBN = int(ISBN)
        if(int(ISBN) < 9780000000000 or int(ISBN) > 9799999999999):
            print(ISBN_ERRONEO)
            raise ValueError
        return True
    except ValueError:
        return False
    
def validarGenero(genero):
    try:
        genero = genero
        if(genero != generos[1] and genero != generos[2] and genero != generos[3]):
            print("El genero ingresado no es valido")
            raise Exception
        return True
    except Exception:
        return False

def pedirDatosLibro():
    nombre = str(input(INGRESE_EL + NOMBRE + DESEA_DEV))
    #print(nombre)
    
    ISBN = ""
    while(ISBN == ""):
        ISBN = int(input(INGRESE_EL + ISBN_ + DESEA_DEV))
        if(validarISBN(ISBN) == False):
            ISBN = ""
    #print(ISBN)
        
    num_paginas = (input(INGRESE_EL + NUM_PAGINAS + DESEA_DEV))
    #print(num_paginas)
    
    genero = False
    while(genero == False):
        genero = (input(INGRESE_EL + GENERO + DESEA_DEV))
        if(validarGenero(genero) == False):
            genero = False
    #print(genero)
    
    retraso = (input(INGRESE_EL + RETRASO))
    #print(retraso)
    
    #print(nombre)
    libro_creado = Libro(nombre, ISBN, num_paginas, genero, retraso)
    #imprimirLibro(libro_creado)
    
    return libro_creado
    
def sacarLibroPilaAleatoria():
    
    if(PilaCienciaFiccion.isEmpty() != True and PilaMisterio.isEmpty() != True and PilaFantasia.isEmpty() != True):
        while(True):
            genero = random.randint(0,2)
            match genero:
                case 0:
                    if(PilaCienciaFiccion.isEmpty() == False):
                        
                        return PilaCienciaFiccion.pop()
                    else:
                        continue

                case 1:
                    if(PilaMisterio.isEmpty() == False):
                        
                        return PilaMisterio.pop()
                    else:
                        continue
                    
                case 2:
                    if(PilaFantasia.isEmpty() == False):
                          
                        return PilaFantasia.pop()  
                    else:
                        continue          
    else:
        print(ALL_EMPTY)
        return False
    
def ordenarLibro():
    if(LibrosDevueltos.isEmpty() == False):
        libro = LibrosDevueltos.pop()
    else:
        print(PILA_VACIA)
        return False
    
    if(libro.genero == generos[0]):
        PilaCienciaFiccion.push(libro)
    elif(libro.genero == generos[1]):
        PilaMisterio.push(libro)
    elif(libro.genero == generos[2]):
        PilaFantasia.push(libro)
    else:
        print(GENERO_INVALIDO)
        return False
    
    #return libro   
    
def devolverLibroManual():
    LibrosDevueltos.push(pedirDatosLibro())
    
def devolverLibroAuto(libro):
    LibrosDevueltos.push(libro)

def vaciarPila(PILA):
    while(PILA.isEmpty() == False):
        PILA.pop()
    return True

def iniciarSimulacion():
    contador1 = 0
    contador2 = 0
    
    print(VACIANDO_PILA)
    
    vaciarPila(LibrosDevueltos)
    vaciarPila(PilaCienciaFiccion)
    vaciarPila(PilaMisterio)
    vaciarPila(PilaFantasia)
    
    print(INIT_SIMULACION)
    
    while(contador1 < 30):
        time.sleep(1)
        if(contador1%2 == 0):
            #Devolviendo libro
            libroaux_simulacion = crearLibrosImaginarios()
            print(EVENTO + LIB_DEVUELTO)
            print(str(libroaux_simulacion.ISBN) + "\n")
            devolverLibroAuto(libroaux_simulacion)
            
        if(contador1%3 == 0):
            #Ordenando libro
            print(EVENTO + LIB_ORDENADO)
            print(PILA_DEVUELTO + imprimirPilaSimu(LibrosDevueltos))
            ordenarLibro()
            print(PILA_CIENCIA_FICCION + imprimirPilaSimu(PilaCienciaFiccion))
            print(PILA_FANTASIA + imprimirPilaSimu(PilaFantasia))
            print(PILA_MISTERIO + imprimirPilaSimu(PilaMisterio))
            print(" ")
        contador1 += 1
    
    print(CIERRE_BIBLIOTECA)
    print(COMIENZO_ORDENAR)
    
    while(True):
        time.sleep(1)
        
        if(LibrosDevueltos.isEmpty() == False):
            sig_libro = LibrosDevueltos.top()
        if(ordenarLibro() == True):
            print(EVENTO + CON_ISBN + str(sig_libro.ISBN) + DEVUELTO_ESTANTERIA + "\n")
        
        if(contador2%2 == 0):
            libro = sacarLibroPilaAleatoria()
            if(libro == False and LibrosDevueltos.isEmpty() == True):
                break
            else:
                print(EVENTO + LIB_DEVUELTO)
                print(LIBRO + CON_ISBN + str(libro.ISBN) + DEVUELTO_ESTANTERIA + "\n")
        contador2 += 1
        
    print(FIN_SIMULACION)
    return True
      
def imprimirLibroSimu(libro):
    return str(libro.ISBN)
    
def cambiarLibroPila(PILA , libro):
    PILA.push(libro)

def imprimirPila(PILA):
    i = 0
    pilaaux = Pila()
    if(PILA.isEmpty() == True):
        print(PILA_VACIA)
        return False
    while(PILA.isEmpty() == False):
        
        
        j = i + 1
        print(LIB_DEVUELTO + str(j) + ":")
        libroaux = PILA.pop()
        libroaux.imprimirLibro()
        print(" ")
        cambiarLibroPila(pilaaux, libroaux)
        i += 1
    
    while(pilaaux.isEmpty() == False):
        libroaux2 = pilaaux.pop()
        cambiarLibroPila(PILA, libroaux2)
    return True

def imprimirPilaSimu(PILA):
    i = 0
    pilaaux = Pila()
    cadena = ""
    while(PILA.isEmpty() == False):
        
        
        j = i + 1
        libroaux = PILA.pop()
        if(i == 0):
            cadena = cadena + imprimirLibroSimu(libroaux)
        else:
            cadena = cadena + ", " + imprimirLibroSimu(libroaux)
        cambiarLibroPila(pilaaux, libroaux)
        i += 1
    
    while(pilaaux.isEmpty() == False):
        libroaux2 = pilaaux.pop()
        cambiarLibroPila(PILA, libroaux2)
    return cadena
    
def verInfoLibro():
    if(LibrosDevueltos.isEmpty() == False):
        LibrosDevueltos.pila[LibrosDevueltos.size()-1].imprimirLibro()
    else:
        print("No hay libros en la pila de libros devueltos")
    return True
    
def salir():
    print("Gracias por usar la aplicacion")
    sys.exit()
#--------------------------------------------------------------------------------------------------


while(True):
    print(LibrosDevueltos.size())
    opcion = leerOpcion()
    if(opcion == 7):
        salir()
    
    
    match opcion:
        case 0:
            devolverLibroAuto(crearLibrosImaginarios())
        case 1:  
            while(True): 
                match int(input(AUTO_MANUAL)):
                    case 1:
                        devolverLibroManual()
                        
                        break
                    case 2:
                        print(LibrosDevueltos.size())
                        devolverLibroAuto(crearLibrosImaginarios())
                        
                        break
                    case _:
                        print(NOT_OP)
                        continue
       
        case 2:
            ordenarLibro()
            
        case 3:
            imprimirPila(LibrosDevueltos)
        case 4:
            subopcion = int(input(PILA_ELEGIDAD))
            match subopcion:
                case 1:
                    imprimirPila(PilaCienciaFiccion)
                case 2:
                    imprimirPila(PilaMisterio)
                case 3:
                    imprimirPila(PilaFantasia)

        case 5:
            verInfoLibro()

        case 6:
            iniciarSimulacion()
        case 7:
            salir()