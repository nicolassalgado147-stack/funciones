def nicolas(nicolassalgado):
    nicolassalgado = ''.join(chr(65 + (ord(c)-65+1)%26) if c.isupper() else c for c in nicolassalgado)
    return nicolassalgado

if __name__=='__main__':
    print(nicolas('ABC'))
