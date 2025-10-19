def nicolas(nicolassalgado):
    nicolassalgado = [i for i in range(nicolassalgado) if i%7==0]
    return nicolassalgado

if __name__=='__main__':
    print(nicolas(50))
