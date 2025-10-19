def nicolas(nicolassalgado):
    nicolassalgado = [i for i in range(1, nicolassalgado+1) if i%10==0]
    return nicolassalgado

if __name__=='__main__':
    print(nicolas(100))
