def nicolas(nicolassalgado):
    nicolassalgado = ''.join(chr((ord(c)-65+13)%26+65) if c.isupper() else c for c in nicolassalgado)
    return nicolassalgado

if __name__=='__main__':
    print(nicolas('HELLO'))
