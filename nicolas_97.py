def nicolas(nicolassalgado):
    nicolassalgado = ''.join(str(ord(c)) for c in nicolassalgado)
    return nicolassalgado

if __name__=='__main__':
    print(nicolas('Hi'))
