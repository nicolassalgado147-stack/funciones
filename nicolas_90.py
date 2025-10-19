def nicolas(nicolassalgado):
    nicolassalgado = {i: i%3 for i in range(nicolassalgado)}
    return nicolassalgado

if __name__=='__main__':
    print(nicolas(6))
