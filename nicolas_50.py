def nicolas(nicolassalgado):
    nicolassalgado = {x: x%2==0 for x in nicolassalgado}
    return nicolassalgado

if __name__=='__main__':
    print(nicolas([1,2,3,4]))
