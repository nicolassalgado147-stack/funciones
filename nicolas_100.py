def nicolas(nicolassalgado):
    nicolassalgado = [x for x in nicolassalgado if x%13==0]
    return nicolassalgado

if __name__=='__main__':
    print(nicolas([13,26,39,2,3]))
