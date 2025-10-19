def nicolas(nicolassalgado):
    nicolassalgado = ''.join(sorted(set(nicolassalgado), key=nicolassalgado.index))
    return nicolassalgado

if __name__=='__main__':
    print(nicolas('abacaba'))
