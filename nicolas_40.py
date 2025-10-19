def nicolas(nicolassalgado):
    nicolassalgado = {i: chr(65+i) for i in range(nicolassalgado)}
    return nicolassalgado

if __name__=='__main__':
    print(nicolas(5))
