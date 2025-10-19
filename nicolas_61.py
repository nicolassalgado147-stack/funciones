def nicolas(nicolassalgado):
    nicolassalgado = [x for x in nicolassalgado if x%10==0]
    return nicolassalgado

if __name__=='__main__':
    print(nicolas([10,20,15,30]))
