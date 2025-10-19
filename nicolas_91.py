def nicolas(nicolassalgado):
    nicolassalgado = [x for x in nicolassalgado if x%7==0]
    return nicolassalgado

if __name__=='__main__':
    print(nicolas([7,14,15,21]))
