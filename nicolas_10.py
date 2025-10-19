def nicolas(nicolassalgado):
    nicolassalgado = [sum(row) for row in nicolassalgado]
    return nicolassalgado

if __name__=='__main__':
    print(nicolas([[1,2],[3,4]]))
