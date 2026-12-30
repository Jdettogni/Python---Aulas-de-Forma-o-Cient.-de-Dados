#das várias formas de listas
lst =[1,2,3,4,5]
print(lst)

#vários valores
lst2 = [1,2,3,"4",True]
print(lst2)

#listas dentro de outras
lst3 = [12,[1,2,3,4,5],"a"]
print(lst3)
print(lst3[1]+[3])


print("xxxxxxxxxxxxxxxx")
#listas com intervalos range
lst4 = list(range(0,10))

print(list)

#comprimento da lista
print(len(lst))

#acessando um elemento da listas
print(lst[0])

#a posição 1 da lista acima é outra lista
print(lst3[1])

#alaterando a lista
lst[0] = 4
print(lst)

print("xxxxxxxxxxxxxxxx")

#percorrendo a lista com for
for n in range(0, len(lst4)):
    print(lst4[n]+1)

print("NOVOS EXERCÍCIOS")
#OUTROS EXERCÍCIOS
nums = [10, 20, 30]
print(nums)

nums.append(40)
print(nums)
nums.append(50)        # [10, 20, 30, 40]
print(nums)
nums.insert(1, 15)
print(nums)
nums.insert(2, 25)     # [10, 15, 20, 30, 40]
print(nums)
removido = nums.pop()  # removido = 40; nums = [10, 15, 20, 30]
print(nums)
removendo = nums.pop()
print(nums)
nums.remove(15)        # [10, 20, 30]
print(nums)
nums.remove(25)
print(nums)
nums.extend([50, 60])  # [10, 20, 30, 50, 60]
print(nums)
nums.extend([50,70])
print(nums)

print("OUTROS EXERCÍCIOS")

letras = ["a", "b", "c", "d", "e", "f"]

print(letras[1:4])    # ['b', 'c', 'd']
print(letras[:3])     # ['a', 'b', 'c'] (do início até 3)
print(letras[2:])     # ['c', 'd', 'e', 'f'] (de 2 até o fim)
print(letras[::2])    # ['a', 'c', 'e'] (pulando de 2 em 2)

print(letras[::-1])   # ['f', 'e', 'd', 'c', 'b', 'a'] (invertida)
print(letras[::-2]) 

valores = [10, 20, 30, 40, 50]
print(sum(valores))                          # 150
print(sum(valores[1:4]))                     # 90 (20 + 30 + 40)
print(sum(valores[1:3]))  
print(sum(x for x in valores if x >= 30))# 120
print(sum(y for y in valores if y <= 50))    
print("xxxxxxxxxxxxxxxx")
print(sum(y for y in valores if y >= ((valores.index(20))*10)))
print(sum(y for y in valores if y <= ((valores[2])*10)))   
print(valores.index(30))
