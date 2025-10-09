# Programa que calcula el area y perimetro de un rectangulo 
print()
print("""
   ⠀⠀⣀⡤⢤⣄⠀⣠⡤⣤⡀⠀⠀⠀
⠀⠀⢀⣴⢫⠞⠛⠾⠺⠟⠛⢦⢻⣆⠀⠀
⠀⠀⣼⢇⣻⡀⠀⠀⠀⠀⠀⠀⢸⡇⢿⣆⠀
⠀⢸⣯⢦⣽⣷⣄⡀⠀⢀⣴⣿⣳⣬⣿⠀
⢠⡞⢩⣿⠋⠙⠳⣽⢾⣯⠛⠙⢹⣯⠘⣷
⠀⠈⠛⠃⠀⠀⠀⠀⠀⠀⠀⠀⠀⠙⠋⠁⠀⠀
        """)
print("Sistema rectangulo")
base = float(input("Ingrese base: "))
altura = float(input("Ingrese altura: "))

# Calculos 
area = base * altura/2
perimetro = 2*(base + altura)

# Mostrar resultados 
print("resultados")
print("Area: ",area.__round__(2))
print("perimetro",perimetro.__round__(2))
