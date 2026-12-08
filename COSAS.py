### Ejercicio 6

##En programación funcional, un *plegado por la izquierda* o función **reduce** es una función de orden superior que representa el siguiente patrón de cálculo: 
# dada una función de dos argumentos $f$ (llamada *de combinación*), una secuencia $v_1,\ldots,v_n$ y un valor inicial $v_0$, devuelve el valor $f(\ldots f(f(v_0,v_1),v_2),\ldots,v_n)$. 
# En el caso de que no se proporcione valor inicial, calcula $f(\ldots f(f(v_1,v_2),v_3),\ldots,v_n)$ (en python, esta función está definida en el módulo `functools`, 
# pero en este ejercicio se pide implementarla directamente).

##Se pide:

##* Definir la función `reduce` en python.
##* Aplicarla para obtener una función `suma` que sirva tanto para sumar los elementos de un iterable cuyos elementos son números, 
# como para concatenar los elementos de un iterable de strings (supondremos que el iterable nunca es vacío).
##* Aplicarla para definir una función `une` que recibe una lista de conjuntos y devuelve su unión.

lista = [2,3,4,5]

def reduce(f, iterable, inicial=None):
    elementos = list(iterable)

    if inicial is None:
        acuumulador = elementos[0]
        elementos = elementos[1:]
    else:
        acumulador = inicial
    
    for elemento in elementos:
        acumulador = f(acumulador, elemento)
    
    return acumulador

def suma(iterable):
    return reduce(lambda a, b: a +b, iterable)

def une(conjuntos):
    return reduce(lambda a,b: a|b, conjuntos, set())

print(une([{1,2},{2,3},{4,5}]))