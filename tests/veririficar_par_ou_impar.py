def verificar_par_ou_impar (numero):
    if numero % 2 ==0:
        return "O número é par"
    else:
        return "O número é ímpar"
    
entrada = int(input("Digite um numero:"))
resultado = verificar_par_ou_impar(entrada)
print (resultado)


def par_ou_impar(numero):
    if numero % 2 == 0:
        return " O número {numero} é par (even)"
    else:
        return " O número {numero} é impar (odd)"
    
entrada = int (input(" Digite um número:"))
resultado = par_ou_impar(entrada)
print (resultado)
    