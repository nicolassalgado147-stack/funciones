def nicolas(nicolassalgado):
    nicolassalgado = [i for i in range(nicolassalgado) if str(i).count('1')>0]
    return nicolassalgado

if __name__=='__main__':
    print(nicolas(30))
