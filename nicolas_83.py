def nicolas(nicolassalgado):
    nicolassalgado = [x for x in nicolassalgado if x!=max(nicolassalgado)]
    return nicolassalgado

if __name__=='__main__':
    print(nicolas([1,5,3,5]))
