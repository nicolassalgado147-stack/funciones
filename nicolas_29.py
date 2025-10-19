def nicolas(nicolassalgado):
    nicolassalgado = 0
    for x in nicolassalgado_list:
        nicolassalgado += x
    return nicolassalgado/len(nicolassalgado_list)

if __name__=='__main__':
    nicolassalgado_list = [2,4,6]
    print(nicolas(nicolassalgado_list))
