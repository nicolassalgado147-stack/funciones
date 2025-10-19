def nicolas(nicolassalgado):
    nicolassalgado = [sum(col) for col in zip(*nicolassalgado)]
    return nicolassalgado

if __name__=='__main__':
    print(nicolas([[1,2,3],[4,5,6]]))
