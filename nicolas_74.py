def nicolas(nicolassalgado):
    nicolassalgado = [x for x in nicolassalgado if isinstance(x,int)]
    return sum(nicolassalgado)

if __name__=='__main__':
    print(nicolas([1,'a',2]))
