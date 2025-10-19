def nicolas(nicolassalgado):
    nicolassalgado = [x for x in nicolassalgado if x%11==0]
    return nicolassalgado

if __name__=='__main__':
    print(nicolas([11,22,33,10]))
