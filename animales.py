def animales(animal):
    '''
    Como hace el animalito?
    '''
    animal = animal.strip().lower()   # normaliza entrada

    if animal == 'gato':
        print('miau')
    elif animal == 'perro':           # cambiado de if a elif
        print('guau')
    elif animal == 'fox':             # cambiado de if a elif
        print('https://www.youtube.com/watch?v=jofNR_WkoCE')
    else:
        raise ValueError('animal no reconocido :(')
