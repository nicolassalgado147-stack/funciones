def nicolas(nicolassalgado):
    nicolassalgado = [x for x in nicolassalgado if x>0]
    return len(nicolassalgado)

if __name__=='__main__':
    print(nicolas([-1,0,3,5]))
