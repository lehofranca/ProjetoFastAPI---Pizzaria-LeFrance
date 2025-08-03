# Bloco simples de conversão de dados em Python

valor_str_inteiro = "10"
valor_str_decimal = "3.14"
valor_int = 42
valor_float = 7.5

# String para int
int_convertido = int(valor_str_inteiro)
print("String para int:", int_convertido)

# String para float
float_convertido = float(valor_str_decimal)
print("String para float:", float_convertido)

# Int para string
str_convertido_do_int = str(valor_int)
print("Int para string:", str_convertido_do_int)

# Float para string
str_convertido_do_float = str(valor_float)
print("Float para string:", str_convertido_do_float)

# Int para float
float_de_int = float(valor_int)
print("Int para float:", float_de_int)

# Float para int (atenção: trunca casas decimais!)
int_de_float = int(valor_float)
print("Float para int:", int_de_float)
