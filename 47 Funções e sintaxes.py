#Função
def imprime():
  print("esta é uma função do python")
  return

imprime()

def potencia_par(n):
  return n * n

parametro = 5
resultado = potencia_par(parametro)
print(resultado)

def intervalo (inic=1, fim=10):
  for inic in range (inic, fim+1) :
    print(inic)

intervalo (5,10)
intervalo()


x = 10
y = True
z = "aprendendo"

print(type(x))
print(type(y))
print(type(z))

print("informe o valor:")
i = input()
#Mostra tipo da variável
print(type(i))
print(type(int(i)))


