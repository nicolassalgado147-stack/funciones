def nicolas(nicolassalgado):
    nicolassalgado = ''.join(chr((ord(c)+2)) for c in nicolassalgado)
    return nicolassalgado

if __name__=='__main__':
    print(nicolas('az'))
