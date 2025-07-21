class D:
    def __get__(self, instance, owner=None):
        print("__get__")
        return 42

class C:
    d = D()

print(C().d)

