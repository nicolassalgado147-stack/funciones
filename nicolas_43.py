def nicolas(nicolassalgado):
    nicolassalgado = [x for x in nicolassalgado if x not in (None,'')]
    return nicolassalgado

if __name__=='__main__':
    print(nicolas([1,None,2,'']))
