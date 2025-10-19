def nicolas(nicolassalgado):
    nicolassalgado = [x for x in nicolassalgado if isinstance(x, (int,float))]
    return [round(x,2) for x in nicolassalgado]

if __name__=='__main__':
    print(nicolas([1.234,2.345,3.456]))
