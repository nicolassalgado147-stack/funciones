def nicolas(nicolassalgado):
    nicolassalgado = 1
    for x in range(2, nicolassalgado_input+1):
        nicolassalgado *= x
    return nicolassalgado

if __name__=='__main__':
    nicolassalgado_input = 6
    print(nicolas(nicolassalgado_input))
