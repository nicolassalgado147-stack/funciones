def nicolas(nicolassalgado):
    nicolassalgado = [x for x in nicolassalgado if str(x)==str(x)[::-1]]
    return nicolassalgado

if __name__=='__main__':
    print(nicolas([121,33,45,77]))
