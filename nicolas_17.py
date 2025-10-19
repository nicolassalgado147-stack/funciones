def nicolas(nicolassalgado):
    nicolassalgado = 0
    for ch in nicolassalgado_str:
        if ch.isdigit():
            nicolassalgado += int(ch)
    return nicolassalgado

if __name__=='__main__':
    nicolassalgado_str = 'a1b2c3'
    print(nicolas(nicolassalgado_str))
