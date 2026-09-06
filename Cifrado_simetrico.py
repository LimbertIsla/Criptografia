import os
class Cifrado_Simetrico:
    def __init__(self, mensaje, clave):
        self.mensaje = mensaje
        self.clave = clave
    def getMensaje(self):
        return self.mensaje
    def getClave(self):
        return self.clave

    def cifrar(self):
        cadenaCifrada = ""
        for i in range(len(self.getMensaje())):
            cadenaCifrada += format((ord(self.getMensaje()[i]) ^ ord(clave[i% len(clave)])),"02x")
        print(cadenaCifrada)
        return cadenaCifrada

    def descifrar(self, mensajeCifrado):
        mensajeDescifrado = ""
        for i in range(0,len(mensajeCifrado),2):
            mensajeDescifrado += chr(int(mensajeCifrado[i:i+2], 16) ^ ord(self.getClave()[i//2 % len(self.getClave())]))
        print(mensajeDescifrado)

    def leerArchivo(self, mensajeCifrado):
        with open("D:/Universidad/Docencia/2026/02-2026/CRI201/Ejercicios/claves.txt", "r", encoding="utf-8") as archivo:
            for palabra in archivo:
                self.descifrarDiccionario(mensajeCifrado, palabra.strip())

    def descifrarDiccionario(self, mensajeCifrado, clave):
        mensajeDescifrado = ""
        for i in range(0,len(mensajeCifrado),2):
            mensajeDescifrado += chr(int(mensajeCifrado[i:i+2], 16) ^ ord(clave[i//2 % len(clave)]))
        print(mensajeDescifrado+" CLAVE = "+clave)


os.system('cls')
mensaje = input("Introduzca el mensaje: ")
clave = input("Introduzca la clave: ")
objeto = Cifrado_Simetrico(mensaje, clave)
#resultadoCifrado = objeto.cifrar()
#objeto.descifrar(resultadoCifrado)
objeto.leerArchivo("3e060202550912170c4f0b05491b0d5501040d1a0e0413490b0d161e08131d0e0a19454e001a010e430c050b1b19020c55080443191d1b130b0f4d553c0e101d0a1c1f061c0e10021506490b0b140c00431402000f00150f04490d16140241151c0300131b0f01190941061a4f0b1a490f0f1203130a1d020156181b0655080410081d1c1905020207030f430c014e051c4e17141e040247")