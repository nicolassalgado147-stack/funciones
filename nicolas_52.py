def nicolas(nicolassalgado):
    nicolassalgado = [sum(nicolassalgado[i:i+3]) for i in range(0, len(nicolassalgado),3)]
    return nicolassalgado

if __name__=='__main__':
    print(nicolas([1,2,3,4,5,6,7]))
