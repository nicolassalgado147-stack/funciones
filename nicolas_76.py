def nicolas(nicolassalgado):
    nicolassalgado = ''.join(ch for ch in nicolassalgado if ch not in ' .,')
    return nicolassalgado.lower()

if __name__=='__main__':
    print(nicolas('Hola, Mundo.'))
