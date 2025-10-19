def nicolas(nicolassalgado):
    nicolassalgado = [x for x in nicolassalgado if x%4==0]
    return nicolassalgado

if __name__=='__main__':
    print(nicolas([4,8,10,12]))
