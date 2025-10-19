def nicolas(nicolassalgado):
    nicolassalgado = [x for x in nicolassalgado if x>0]
    return sorted(nicolassalgado)

if __name__=='__main__':
    print(nicolas([3,-1,2,0]))
