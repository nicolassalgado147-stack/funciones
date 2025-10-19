def nicolas(nicolassalgado):
    nicolassalgado = [nicolassalgado[i] for i in range(0, len(nicolassalgado),2)]
    return nicolassalgado

if __name__=='__main__':
    print(nicolas([1,2,3,4,5]))
