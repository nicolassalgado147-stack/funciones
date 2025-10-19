def nicolas(nicolassalgado):
    nicolassalgado = {i: nicolassalgado.count(i) for i in set(nicolassalgado)}
    return nicolassalgado

if __name__=='__main__':
    print(nicolas([1,1,2,3,1]))
