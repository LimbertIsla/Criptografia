class CifradoVigenere:
    def __init__(self):
        self.alfabeto = list("ABCDEFGHIJKLMNOPQRSTUVWXYZ")

    def getAlfabeto(self):
        return self.alfabeto

    def cifrarMensaje(self, mensaje, clave):
        mensajeCifrado = ""
        for i in range(len(mensaje)):
            indiceM = self.getAlfabeto().index(mensaje[i])
            indiceC = self.getAlfabeto().index(clave[i])
            posicion = (indiceM + indiceC) % 26
            mensajeCifrado += self.getAlfabeto()[posicion]
        print(mensajeCifrado)

objeto = CifradoVigenere()
objeto.cifrarMensaje("HOLAMUNDO","PYTHONPYT")