def nicolas(nicolassalgado):
    nicolassalgado = [x for x in range(nicolassalgado) if x%4==1]
    return nicolassalgado

if __name__=='__main__':
    print(nicolas(20))
