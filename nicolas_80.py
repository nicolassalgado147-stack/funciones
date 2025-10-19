def nicolas(nicolassalgado):
    nicolassalgado = ''.join(chr(ord(c)) for c in nicolassalgado)
    return nicolassalgado

if __name__=='__main__':
    print(nicolas('xyz'))
