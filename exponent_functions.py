print("Primeira maneira de fazer exponenciação")
print(" 2 ** 3 o resultado será 8")
print(2**3)

print("Usando o for para fazer exponenciação")
def raise_to_power(base_num, pow_num):
    result = 1
    for index in range(pow_num):
        result = result * base_num
    return result

print(raise_to_power(3,4))
