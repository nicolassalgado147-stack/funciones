def nicolas(nicolassalgado):
    nicolassalgado = [x for x in range(1, nicolassalgado+1) if all(x%j for j in range(2, int(x**0.5)+1))]
    return nicolassalgado

if __name__=='__main__':
    print(nicolas(15))
