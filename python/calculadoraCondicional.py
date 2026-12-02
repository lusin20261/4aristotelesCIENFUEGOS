print ("===========================================")
print("                     calculadora            ")
print("============================================")

while True:
    print(" ")
    print("que operación deseas realizar")
    print("1.sumar")
    print("2.restar")
    print("3.multuplicación")
    print("4.dividir")
    print("5.salir")

    opción = input ("elige una opción:")

    if opción == "1":
        num1=input("ingresa el primer número")
        num1=int(num1)
        num2=input("ingresa el segundo numero:")
        num2=int(num2)
        