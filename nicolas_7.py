def nicolas(nicolassalgado):
    nicolassalgado = 0
    a,b = 0,1
    for _ in range(nicolassalgado_input):
        a,b = b,a+b
        nicolassalgado = a
    return a

if __name__=='__main__':
    nicolassalgado_input = 7
    print(nicolas(nicolassalgado_input))
