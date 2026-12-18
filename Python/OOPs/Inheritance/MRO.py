#1.
class A:
    def dispA(self):
        print("A")
print(A.mro())


class B(A):
    def dispB(self):
        print("B")
print(B.mro())


class C(A):
    def dispC(self):
        print("c")
print(C.mro())


class D(B):
    def dispB(self):
        print("D")
print(D.mro())


class E(B,C):
    def dispB(self):
        print("E")
print(E.mro())



class F(C):
    def dispB(self):
        print("F")
print(F.mro())


class G(D,E):
    def dispB(self):
        print("G")
print(G.mro())


class H(E,F):
    def dispB(self):
        print("H")
print(H.mro())


class I(G,H):
    def dispB(self):
        print("I")
print(I.mro())



#1.
# class A:
#     def dispA(self):
#         print("A")
# print(A.mro())


# class B(A):
#     def dispB(self):
#         print("B")
# print(B.mro())


# class C(A):
#     def dispC(self):
#         print("c")
# print(C.mro())


# class D(B,C):
#     def dispB(self):
#         print("D")
# print(D.mro())


# class E(D):
#     def dispB(self):
#         print("E")
# print(E.mro())



# class F(D):
#     def dispB(self):
#         print("F")
# print(F.mro())


# class G(F,E):
#     def dispB(self):
#         print("G")
# print(G.mro())



#2.
