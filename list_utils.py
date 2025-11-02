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
    
def first_elements(list_of_lists):
    """
    Recibe una lista de listas y devuelve una lista con los primeros elementos de la original
    """
    result = []
    for list in list_of_lists:
        result.append(list[0])
    return nth_elements(list_of_lists, 0)

def nth_elements(list_of_lists, n):
    """
    Recibe una lista de listas y devuekve una lista
    con los enésimos elementos de la original
    """
    result = []
    for list in list_of_lists:
        result.append(list[n])
    return result

def transpose(matrix):
    """
    Recibe una matriz y devuelve su transpuesta
    """
    # Creo una maatriz y devuelvo su transpuesta
    transp = []
    # desde cero hasta el último indice de las columnas originales
    for n in range(len(matrix[0])):
    # extraigo los valores enésimos y se los encasqueto a transp
        transp.append(nth_elements(matrix, n))
    #devuelvo transp
    return transp

def displace(l, distance, filler=None):
    if distance == 0:
        return l
    elif distance > 0:
        filling = [filler] * distance
        res = filling + l
        res = res[: -distance]
        return res
    else:
        filling = [filler] * abs(distance)
        res = l + filling
        res = res[abs(distance):]
        return res

def displace_matrix(m, filler=None):
    # creamos una matriz vacía
    d = []
    # por cada columna de la matriz original la desplazamos su indice -1
    for i in range(len(m)):       
    # añadimos la columna desplazada a m
        d.append(displace(m[i], i - 1, filler))
    # devolvemos p
    return d

def reverse_list(l):
    return list(reversed(l))

def reverse_matrix(matrix):
    rm = []
    for col in matrix:
        rm.append(reverse_list(col))
    return rm

def all_same(l):
    # devuelve true si elemento son iguales
    if l == []:
        return True
    else:
        same = True
        first = l[0]
        for elt in l:
            if elt != first:
                same = False
                break
        return same

    