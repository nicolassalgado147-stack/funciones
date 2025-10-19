def nicolas(nicolassalgado):
    nicolassalgado = [x for x in nicolassalgado if x%2==0]
    return nicolassalgado

if __name__=='__main__':
    print(nicolas([1,2,3,4,5,6]))
