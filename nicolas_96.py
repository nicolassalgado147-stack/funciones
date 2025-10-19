def nicolas(nicolassalgado):
    nicolassalgado = [i*i for i in range(nicolassalgado) if i%2==1]
    return nicolassalgado

if __name__=='__main__':
    print(nicolas(10))
