def nicolas(nicolassalgado):
    nicolassalgado = [nicolassalgado[i:i+2] for i in range(0, len(nicolassalgado),2)]
    return nicolassalgado

if __name__=='__main__':
    print(nicolas('abcdef'))
