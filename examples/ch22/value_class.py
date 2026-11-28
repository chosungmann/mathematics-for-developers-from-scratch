import math


class Value:
    """숫자 하나. 자기가 어떤 값들로 만들어졌는지와, 그래디언트를 거꾸로 넘기는 법을 기억한다."""

    def __init__(self, data, parents=()):
        self.data = data
        self.gradient = 0.0
        self.parents = parents
        self.pass_gradient_back = lambda: None

    def __add__(self, other):
        other = other if isinstance(other, Value) else Value(other)
        result = Value(self.data + other.data, (self, other))

        def pass_gradient_back():
            self.gradient += result.gradient
            other.gradient += result.gradient

        result.pass_gradient_back = pass_gradient_back
        return result

    def __mul__(self, other):
        other = other if isinstance(other, Value) else Value(other)
        result = Value(self.data * other.data, (self, other))

        def pass_gradient_back():
            self.gradient += other.data * result.gradient
            other.gradient += self.data * result.gradient

        result.pass_gradient_back = pass_gradient_back
        return result

    def __pow__(self, exponent):
        result = Value(self.data**exponent, (self,))

        def pass_gradient_back():
            self.gradient += exponent * self.data ** (exponent - 1) * result.gradient

        result.pass_gradient_back = pass_gradient_back
        return result

    def tanh(self):
        result = Value(math.tanh(self.data), (self,))

        def pass_gradient_back():
            self.gradient += (1 - result.data**2) * result.gradient

        result.pass_gradient_back = pass_gradient_back
        return result

    __radd__ = __add__
    __rmul__ = __mul__

    def __sub__(self, other):
        return self + other * -1

    def backward(self):
        order, seen = [], set()

        def visit(value):
            if value not in seen:
                seen.add(value)
                for parent in value.parents:
                    visit(parent)
                order.append(value)

        visit(self)
        self.gradient = 1.0
        for value in reversed(order):
            value.pass_gradient_back()


print("Value 클래스를 만들었어요.")
