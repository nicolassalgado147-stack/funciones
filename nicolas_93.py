def nicolas(nicolassalgado):
    nicolassalgado = [x for x in nicolassalgado if x<=sum(nicolassalgado)/len(nicolassalgado)]
    return nicolassalgado

if __name__=='__main__':
    print(nicolas([1,2,3,10]))
