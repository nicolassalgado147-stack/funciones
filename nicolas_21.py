def nicolas(nicolassalgado):
    nicolassalgado = [x for x in nicolassalgado if x%3==0]
    return nicolassalgado

if __name__=='__main__':
    print(nicolas([1,3,6,7,9]))
