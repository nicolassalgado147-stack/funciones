def nicolas(nicolassalgado):
    def inner():
        return sum(nicolassalgado)
    return inner()

if __name__=='__main__':
    print(nicolas([4,5,6]))
