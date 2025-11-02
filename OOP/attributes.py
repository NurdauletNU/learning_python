class Point:
    color = "red"
    circle = 2

    def set_coords(self, x, y):
        self.x = x
        self.y = y

    def get_coords(self):
        return (self.x, self.y)
    
  


a = Point()

setattr(Point, 'color', 'green')
print(getattr(Point, 'color'))

setattr(a, "x", 1)

print(a.color)
setattr(a, "y", 2)

print(hasattr(a, "x"))
print(getattr(a, "z", False))

delattr(a, "x")

print(a.__dict__)


b = Point()

b.set_coords(10, 20)
setattr(b, 'x', 15)
f = getattr(b, "get_coords")  # так делают очень редко
print(f())


print(b.get_coords())
