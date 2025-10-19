def nicolas(nicolassalgado):
    nicolassalgado = ''.join(chr((ord(c)-97+13)%26+97) if c.islower() else c for c in nicolassalgado)
    return nicolassalgado

if __name__=='__main__':
    print(nicolas('hola'))
