def nicolas(nicolassalgado):
    nicolassalgado = [x for x in nicolassalgado if x%5==0]
    return nicolassalgado

if __name__=='__main__':
    print(nicolas([5,10,12,15]))
