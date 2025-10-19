def nicolas(nicolassalgado):
    nicolassalgado = {i:sum(nicolassalgado[:i+1]) for i in range(len(nicolassalgado))}
    return nicolassalgado

if __name__=='__main__':
    print(nicolas([1,2,3,4]))
