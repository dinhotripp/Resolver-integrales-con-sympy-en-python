# Created on iPhone.
import sympy as sp
import os

os.system('cls')

x, y, z = sp.symbols("x y z")
variable_1 = x
variable_2 = y
variable_3 = z

#(idea: crear una funcion mas pequeña para acortar el codigo)
#(solucion: crear una funcion que imprima la funcion ingresada para integrales indefinidas)

def input_funcion():
    #El usuario ingresa la funcion a analizar
    Entrada_funcion = input("Ingrese la funcion a analizar \n ")
    #convertimos la entrada de cadena a simbolico
    funcion = sp.sympify(Entrada_funcion)
    #imprimir la funcion a integrar
    print("la funcion ingresada es = \n \n ")
    sp.pprint(funcion, use_unicode=True)
    print("\n")
    return funcion

 #funciones que utiliza el programa 
 # funcion#1 integrales definidas de una variable
def Integral_definida_uni():
    funcion = input_funcion()
    #ingresamos los limites 
    Entrada_l_i_x = input("Ingrese el limite Inferior \n ")
    l_i = sp.sympify(Entrada_l_i_x)
    Entrada_l_s_x = input("Ingrese el limite Superior \n")
    l_s = sp.sympify(Entrada_l_s_x)
    print("\n")
    #calculamos la integral
    integral_definida = sp.integrate(funcion,
                                    (variable_1, l_i, l_s))
    print("Resultado de la integral analizada = \n ")
    sp.pprint(integral_definida, use_unicode=True)
    print("\n")
    simplificar = sp.simplify(integral_definida)
    print("Resultado de la integral analizada y simplificada es  = \n ")
    sp.pprint(simplificar, use_unicode=True)
    print("\n")

def Integral_definida_bi():
    funcion = input_funcion()
    #ingresamos los limites
    Entrada_l_i_x = input("Ingrese el limite Inferior respecto a X \n ")
    l_i = sp.sympify(Entrada_l_i_x)
    Entrada_l_s_x= input("Ingrese el limite superior respecto a X\n")
    l_s = sp.sympify(Entrada_l_s_x)
    Entrada_l_i_y = input("Ingrese el limite Inferior respecto a Y\n ")
    l_i_y = sp.sympify(Entrada_l_i_y)
    Entrada_l_s_y= input("Ingrese el limite superior respecto a Y\n")
    l_s_y = sp.sympify(Entrada_l_s_y)
    print("\n")
    #calculamos el resultado de la integral
    integral_definida = sp.integrate(funcion,
                                    (variable_1, l_i, l_s),
                                    (variable_2, l_i_y, l_s_y ))
    print("Resultado de la integral analizada = \n ")
    sp.pprint(integral_definida, use_unicode=True)
    print("\n")
    simplificar = sp.simplify(integral_definida)
    print("Resultado de la integral analizada y simplificada es  = \n ")
    sp.pprint(simplificar, use_unicode=True)
    print("\n")

def Integral_Definida_multi():
    funcion = input_funcion()
    #ingresamos los limites
    Entrada_l_i_x = input("Ingrese el limite Inferior respecto a X\n ")
    l_i = sp.sympify(Entrada_l_i_x)
    Entrada_l_s_x = input("Ingrese el limite superior respecto a X\n")
    l_s = sp.sympify(Entrada_l_s_x)
    Entrada_l_i_y = input("Ingrese el limite Inferior respecto a Y\n ")
    l_i_y = sp.sympify(Entrada_l_i_y)
    Entrada_l_s_y = input("Ingrese el limite superior respecto a Y\n")
    l_s_y = sp.sympify(Entrada_l_s_y)
    Entrada_l_i_z = input("Ingrese el limite Inferior respecto a Z\n")
    l_i_z = sp.sympify(Entrada_l_i_z)
    Entrada_l_s_z = input("Ingrese el limite superior respecto a Z\n")
    l_s_z = sp.sympify(Entrada_l_s_y)
    print("\n")
    #calculamos el resultado de la integral
    integral_definida = sp.integrate(funcion,
                                    (variable_1, l_i, l_s),
                                    (variable_2, l_i_y, l_s_y ),
                                    (variable_3, l_i_z, l_s_z))
    print("Resultado de la integral analizada = \n ")
    sp.pprint(integral_definida, use_unicode=True)
    print("\n")
    simplificar = sp.simplify(integral_definida)
    print("Resultado de la integral analizada y simplificada es  = \n ")
    sp.pprint(simplificar, use_unicode=True)
    print("\n")

#calculo de integrales definidas
def Integral_Definida():
    #imprimir opciones de integrales definida
    print("\n Opciones de Integracion Definidas")
    print(" 1 = Integral Definida")
    print(" 2 = Integral Definida de dos variables")
    print(" 3 = Integral Definida de tres variables")
    
    #introducimos cual opcion desea realizar
    opcion_2 = int(input(" Seleccione la opcion que desea realizar\n\n"))
    if opcion_2 == 1:
        print("\nIntegral Definida de una Variable")
        Integral_definida_uni()
    if opcion_2 == 2:
        print("\nIntegral Definida de Dos Variable")
        Integral_definida_bi()
    if opcion_2 == 3:
        print("\nIntegral Definida de Tres Variable")
        Integral_Definida_multi()
    else :
        print("Vuelva a correr el programa") 

 #Definimos la funcion para integrar integrales indefinidas 
def Integral_Indefinida_uni():
    #llamamos a la funcion que imprime la funcion ingresada
    funcion = input_funcion()
    #Calculamos el resultado de la funcion
    Integral_Indefinida = sp.integrate(funcion, variable_1)
    print("El resultado de la integral indetermina es = \n \n \n")
    sp.pprint(Integral_Indefinida, use_unicode=True)
    print("\n")
    simplificar = sp.simplify(Integral_Indefinida)
    print("Resultado de la integral analizada y simplicada es  = \n \n \n")
    sp.pprint(simplificar, use_unicode=True)
    print("\n")

#Funcion que calcula la integral indefinida de dos variebles 
def Integral_Indefinida_bi():
    #llamamos a la funcion que imprime la funcion ingresada
    funcion = input_funcion()
    #Calculamos el resultado de la funcion integrando respecto  x E y
    Integral_bi = sp.integrate(funcion, variable_1, variable_2)
    #Implimir integrar sin simplificar 
    print("El resultado de la integral indetermina de dos variables es = \n \n \n")
    sp.pprint(Integral_bi, use_unicode=True)
    print("\n")
    #simplificamos 
    simplificada = sp.simplify(Integral_bi)
    print("Resultado de la integral analizada y simplicada es  = \n \n \n")
    sp.pprint( simplificada, use_unicode=True)
    print("\n")

#Funcion que calcula la integral indefinida de tres variebles
def Integral_Indefinida_multi():
    #llamamos a la funcion que imprime la funcion ingresada
    funcion = input_funcion()
    #Calculamos el resultado de la funcion integrando respecto  x E y E z
    Integral_multi = sp.integrate(funcion, variable_1, variable_2, variable_3)
    #Implimir integrar sin simplificar
    print("El resultado de la integral indetermina de tres variables es = \n \n \n")
    sp.pprint(Integral_multi, use_unicode=True)
    print("\n")
    #simplificamos 
    simplificada = sp.simplify(Integral_multi)
    print("Resultado de la integral analizada y simplicada es  = \n \n \n")
    sp.pprint(simplificada, use_unicode=True)
    print("\n")

#calculo de integrales indefinidas
def Integral_Indefinida():
    #imprimir opciones de integrales indefinida
    print("\n Opciones de Integracion Indefinidas")
    print(" 1 = Integral Indefinida de una Variable")
    print(" 2 = Integral Indefinida de dos variables")
    print(" 3 = Integral Indefinida de tres variables")
    
    #introducimos cual opcion desea realizar
    opcion_3 = int(input(" Seleccione la opcion que desea realizar\n\n"))
    if opcion_3 == 1:
        print("\nIntegral Indefinida de una Variable")
        Integral_Indefinida_uni()
    if opcion_3 == 2:
        print("\nIntegral Indefinida de Dos Variable")
        Integral_Indefinida_bi()
    if opcion_3 == 3:
        print("\nIntegral Indefinida de Tres Variable")
        Integral_Indefinida_multi()
    else :
        print("Vuelva a correr el programa") 

#Inicio del programa 
if __name__ == "__main__":
    print("Que tipo de Integral se Analizara")
    print(" 1 = Integral Definida")
    print(" 2 = Integral Indefinida")
    opcion = int(input("Selecione la opcion = \n \n"))
    if opcion == 1:
        Integral_Definida()
    if opcion == 2:
        Integral_Indefinida()
    else:
        print("Vuelva a correr el programa")


#Por: Ronaldo J. Arrieta 
#¡nuevos Cambios dentro del repo

    








 




