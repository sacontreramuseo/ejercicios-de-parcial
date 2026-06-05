"""
Sistema de Gestion de Vuelos
Se desea construir un sistema para gestionar los vuelos de una aerolinea. 
El archivo vuelos.txt contiene un vuelo por linea con el siguiente formato:

CODIGO;DESTINO;AEROLINEA;PASAJEROS;PRECIO_TICKET

Ejemplo:

AR1001;MIAMI;AEROLINEAS;180;85000
LA2050;MADRID;LATAM;210;120000
IB3300;ROMA;IBERIA;95;98000

Consideraciones:
•Los pasajeros y el precio son numeros enteros.
•La recaudacion de un vuelo se calcula como: PASAJEROS x PRECIO_TICKET.
•Un vuelo esta lleno si tiene 200 o mas pasajeros.

Consignas
HECHO 1.Escribir la funcion cargar_vuelos(nombre_archivo) que lea el archivo
y retorne una matriz donde cada fila representa un vuelo.
La funcion debe manejar excepciones e ignorar las lineas vacias o mal formadas. Retornar la matriz completa.

HECHO 2.Escribir la funcion mostrar_tabla(matriz) que imprima los vuelos en formato tabla.
Los textos deben mostrarse en mayusculas.

HECHO 3.Escribir la funcion buscar_vuelo(matriz, codigo) que reciba la matriz y un codigo de vuelo
(sin importar mayusculas/minusculas) y retorne la fila del vuelo si existe, o None si no se encontro.

HECHO 4.Escribir la funcion calcular_recaudacion(pasajeros, precio_ticket)
que calcule y retorne la recaudacion total del vuelo.

HECHO 5.Escribir la funcion agregar_vuelo(matriz, codigo, destino, aerolinea, pasajeros, precio_ticket)
que incorpore un nuevo vuelo a la matriz y retorne la matriz actualizada.

HECHO 6.Escribir la funcion estadistica(matriz) que recorra la matriz y retorne un diccionario con la siguiente estructura:
{
"cantidad_total": int,
"vuelos_llenos": int,
"vuelos_con_lugar": int,
"recaudacion_total": float,
"vuelo_mas_caro": str,
"vuelo_mas_barato": str
}
Donde:
•cantidad_total: total de vuelos cargados.
•vuelos_llenos: vuelos con 200 o mas pasajeros.
•vuelos_con_lugar: vuelos con menos de 200 pasajeros.
•recaudacion_total: suma de (pasajeros x precio_ticket) de todos los vuelos.
•vuelo_mas_caro: codigo del vuelo con mayor precio de ticket.
•vuelo_mas_barato: codigo del vuelo con menor precio de ticket.

#7.Escribir la funcion recursiva suma_pasajeros(matriz, indice) que calcule la cantidad total de
pasajeros en todos los vuelos usando recursion.
Caso base: si el indice es igual al largo de la matriz, retornar 0.
En cada llamada, sumar los pasajeros del vuelo en la posicion indice al resultado recursivo.

8.Escribir la funcion guardar_reporte(matriz, nombre_archivo) que
genere un archivo de texto con el siguiente formato por linea:

CODIGO;DESTINO;RECAUDACION;ESTADO
El estado puede ser LLENO o CON LUGAR.
"""

def cargarVuelo(nombre_archivo):
    matriz=[]
    
    try:
        archivoVuelos = open(nombre_archivo,"r")
        
        print("Archivo encontrado correctamente")
        
        for vuelo in archivoVuelos:
            vuelo = vuelo.strip()
            
            if vuelo=="":
                print("Linea vacia")
            else:
                
                partes = vuelo.split(";")
                
                if len(partes)!=5:
                    print("Linea mal formada")
                else:
                    codigo = partes[0].strip()
                    destino = partes[1].strip()
                    aerolinea = partes[2].strip()
                    pasajeros = int(partes[3].strip())
                    precio = int(partes[4].strip())
                    
                    fila=[codigo,destino,aerolinea,pasajeros,precio]
                    matriz.append(fila)
        archivoVuelos.close()
    except FileNotFoundError:
        print("No se encontro el archivo")
    except Exception as e:
        print("Error",e)
    
    
    
    return matriz

def mostrarMatriz(matriz):
    if(len(matriz))==0:
        print("No hay vuelos cargados")
    else:
        print("#"*60)
        print("CODIGO\t DESTINO \t AEROLINEA\t CANTIDAD PASAJEROS\t PRECIO")
        print("#"*60)
        
        for vuelo in matriz:
            print(vuelo[0].upper(),"\t",vuelo[1].upper(),"\t",vuelo[2].upper(),"\t", vuelo[3],"\t", vuelo[4])
        print("#"*60)
        

def buscarVuelos(matrizVuelos, codigo):
    codigo=codigo.upper()
    
    resultado=None
    
    for vuelo in matrizVuelos:
        if vuelo[0].upper()==codigo:
            resultado=vuelo
            
    return resultado

def calcularRecaudacion(pasajeros, precio_ticket):
    return pasajeros*precio_ticket


def agregar_vuelo(matrizVuelos, codigo, destino, aerolinea, pasajeros, precio_ticket):
    
    nuevoVuelo =[codigo,destino,aerolinea,pasajeros, precio_ticket]
    
    matrizVuelos.append(nuevoVuelo)
    
    print("Vuelo agregado con exito")
    return matrizVuelos

def calcularEstadisticas(matrizVuelos):
    
    if len(matrizVuelos)==0:
        diccionario={
            "cantidad_total": 0,
            "vuelos_llenos": 0,
            "vuelos_con_lugar": 0,
            "recaudacion_total": 0.0,
            "vuelo_mas_caro": None,
            "vuelo_mas_barato": None
        }
        return diccionario
    
    cantidadTotalVuelosCargados= len(matrizVuelos)
    vuelosLlenos=0
    vuelosConLugar=0
    recaudacionTotal=0
    precioMax= matrizVuelos[0][4]
    precioMin= matrizVuelos[0][4]
    codigoMasCaro=matrizVuelos[0][0]
    codigoMasBarato= matrizVuelos[0][0]
    
    
#    CODIGO;DESTINO;AEROLINEA;PASAJEROS;PRECIO_TICKET
    for vuelo in matrizVuelos:
        
        pasajerosVuelo = vuelo[3]
        precioTicket = vuelo[4]
        
        recaudacionTotal+= calcularRecaudacion(pasajerosVuelo,precioTicket)
        
        if pasajerosVuelo>=200:
            vuelosLlenos+=1
        else:
            vuelosConLugar+=1
        
        if precioTicket>precioMax:
            precioMax=precioTicket
            codigoMasCaro=vuelo[0]
        
        if precioTicket<precioMin:
            precioMin=precioTicket
            codigoMasBarato= vuelo[0]
    
    diccionario={
            "cantidad_total": cantidadTotalVuelosCargados,
            "vuelos_llenos": vuelosLlenos,
            "vuelos_con_lugar": vuelosConLugar,
            "recaudacion_total": recaudacionTotal,
            "vuelo_mas_caro": codigoMasCaro,
            "vuelo_mas_barato": codigoMasBarato
        }
    return diccionario


def sumarPasajeros(matrizVuelos, indice):
    
    if indice==len(matrizVuelos):
        return 0
    
    pasajeros= matrizVuelos[indice][3]
    
    return pasajeros + sumarPasajeros(matrizVuelos, indice+1)


#CODIGO;DESTINO;RECAUDACION;ESTADO
#El estado puede ser LLENO o CON LUGAR.
def generarReporte(matrizVuelos, nombreArchivo):
    
    try:
        reporteFinal = open(nombreArchivo,"w")
        
        reporteFinal.write("CODIGO;DESTINO;RECAUDACION;ESTADO\n")
        
        for vuelo in matrizVuelos:
        
            codigo=vuelo[0]
            destino= vuelo[1]
            recaudacion= calcularRecaudacion(vuelo[3],vuelo[4])
            if vuelo[3]>=200:
                estado="LLENO"
            else:
                estado="CON LUGAR"
            
            registro = codigo+";"+destino+";"+str(recaudacion)+";"+estado+"\n"
            
            reporteFinal.write(registro)
        
        reporteFinal.close()
        print("Archivo de reporte por vuelo generado con exito")
        
        
        
    except FileNotFoundError:
        print("No se puede abrir el archivo")
    except Exception as e:
        print("Error al abrir el archivo: ", e)


def main():
    print("Sistema de Vuelos de Aerolineas")
    
    print("#"*60)
    matrizVuelos=cargarVuelo("vuelos.txt")
    
    print()
    mostrarMatriz(matrizVuelos)
    print()
    
    vueloABuscar = input("Ingrese el codigo del vuelo del que desea obtener la informacion")
    
    resultadoBusqueda=buscarVuelos(matrizVuelos,vueloABuscar)
    
    if resultadoBusqueda!=None:
        
        print("Vuelo encontrado")
        print(resultadoBusqueda)
        print("La recaudacion de este vuelo fue de: $", calcularRecaudacion(resultadoBusqueda[3],resultadoBusqueda[4]))
    else:
        print("No se encontro el vuelo")
    
    
    print("#"*60)
    matrizVuelos=agregar_vuelo(matrizVuelos, "ETH259", "ADIS", "ETHIOPIAN AIRLINES", 300, 3698521)
    print("#"*60)
    
    mostrarMatriz(matrizVuelos)
    
    dicResultados=calcularEstadisticas(matrizVuelos)
    
    print("Cantidad total de vuelos: ", dicResultados["cantidad_total"])
    print("Cantidad de vuelos llenos: ", dicResultados["vuelos_llenos"])
    print("Cantidad de vuelos con lugar: ", dicResultados["vuelos_con_lugar"])
    print("Recaudacion total: ", dicResultados["recaudacion_total"])
    print("Vuelo mas caro", dicResultados["vuelo_mas_caro"])
    print("Vuelo mas barato", dicResultados["vuelo_mas_barato"])
    print("#"*60)
    
    print("La cantidad de total de pasajeros de todos los vuelos es: ",sumarPasajeros(matrizVuelos,0))
    
    print("#"*60)
    
    generarReporte(matrizVuelos,"reporteFinalVuelos.txt")
  
    

main()
    

