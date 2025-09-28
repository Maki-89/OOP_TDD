def find_one(lista, needle):
    """
    Devuelve true si encuentra una opcion o mas ocurrencias de needle en list
    """
    return find_n(lista, needle, 1)

def find_n(lista, needle, n):
    """
    Devuelve True si en lista hay n o más ocurrencias de needle
    False si hay menos o si n < 0
    """
    # si n < 0 
    if n >= 0:
        # Inicializamos el índice y el contador
        index = 0
        count = 0
    # mientras no hallamos encontrado al elemento n veces o no hallamos terminado la lista...
        while count < n and index < len(lista):
    # si la encontramos acualizamos el contador
            if needle == lista[index]:
                count = count + 1
    # avanzamos al siguiente elemento
            index = index + 1
    # devolvemos el resultado
        return count >= n
    else:
        return False
    

def find_streak(lista, needle, n):
    """
    Devuelve True si en lista hay n o más needles seguidos
    False, para todo lo demás
    """
    # Si n >= 0
    if n >= 0:
        
        # Inicializo el indice, el contador y el indicador de racha
        streak = False
        index = 0
        count = 0
        # Mientras no haya encontrado a n seguidos y la lista no se haiga acabado....
        while count < n and index < len(lista):
             # si lo encuentro, activo el indicador de racha y pongo a cero el contador
            if needle == lista[index]:
                streak = True
                count = count + 1
            # si no lo encuentro, desactivo el indicador de la racha y pongo a cero el contador
            else:
                streak = False
                count = 0
            # avanzo al siguiente elemento
            index = index + 1
        # devolvemos el resultado de comparar el contador con n Siempre Y Cuando estemos en racha
        return count >= n and streak
    else:
        # para valores de n < 0, no tiene sentido
        return False