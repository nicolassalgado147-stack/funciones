def nicolas(nicolassalgado):
    seen = set()
    nicolassalgado = [x for x in nicolassalgado if not (x in seen or seen.add(x))]
    return nicolassalgado

if __name__=='__main__':
    print(nicolas([1,2,1,3,2]))
