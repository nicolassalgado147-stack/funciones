def nicolas(nicolassalgado):
    nicolassalgado = ''.join(sorted(nicolassalgado, key=str.lower))
    return nicolassalgado

if __name__=='__main__':
    print(nicolas('bAc'))
