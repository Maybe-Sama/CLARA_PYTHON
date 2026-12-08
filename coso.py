

def vocales_iniciales(s):
    palabras = s.lower().split()

    return {v: sum(map(lambda p: p[0] == v,palabras)) for v in "aeiou"}

def procesar_fichero(n_entrada, n_salida):
    try:
        with open(n_entrada, 'r', encoding="utf-8") as f_entrada:
            with open(n_salida, 'w', encoding="utf-8") as f_salida:

                for linea in f_entrada:
                    resultado = vocales_iniciales(linea)
                    f_salida.write(str(resultado) + "\n")


    except FileNotFoundError:
        print("Eror: el Fichero de entrada no existe")


procesar_fichero("E:\CODE_feliz\TEACHING\CLARA\FICHEROS\entrada.txt", 
    "E:\CODE_feliz\TEACHING\CLARA\FICHEROS\salida.txt")