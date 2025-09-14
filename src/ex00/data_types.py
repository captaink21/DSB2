def data_types():
    a = 1
    b = "аааааааа"
    c = 1.1
    d = True
    e = [1, 2]
    f = (1, 2)
    g = {1, 2, 3}
    h = {123: 123}

    types = [type(a), type(b), type(c), type(d), type(e), type(f), type(g), type(h)]
    print([a for a in types])

if __name__ == '__main__':
    data_types()
