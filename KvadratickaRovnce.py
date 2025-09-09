class KvadratickaRovnice:
    def __init__(self):
        self.a = float(input("Zadejte koeficient a: "))
        self.b = float(input("Zadejte koeficient b: "))
        self.c = float(input("Zadejte koeficient c: "))

    def vypocitej(self):
        if self.a == 0:
            print("Není to kvadratická rovnice")
            return

        D = self.b ** 2 - 4 * self.a * self.c

        if D < 0:
            print("Nejsou reálné kořeny")
        elif D == 0:
            x = -self.b / (2 * self.a)
            print("Je jeden reálný kořen:", x)
        else:
            x1 = (-self.b + D ** 0.5) / (2 * self.a)
            x2 = (-self.b - D ** 0.5) / (2 * self.a)
            print("Jsou dva reálné kořeny:", x1, "a", x2)

# Použití:
rovnice = KvadratickaRovnice()
rovnice.vypocitej()