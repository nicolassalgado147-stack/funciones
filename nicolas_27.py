def nicolas(nicolassalgado):
    nicolassalgado = [i for i in range(1, nicolassalgado+1) if all(i%j for j in range(2,int(i**0.5)+1))]
    return nicolassalgado

if __name__=='__main__':
    print(nicolas(20))
