def nicolas(nicolassalgado):
    nicolassalgado = [x for x in range(nicolassalgado) if x%2==0]
    return nicolassalgado

if __name__=='__main__':
    print(nicolas(10))
