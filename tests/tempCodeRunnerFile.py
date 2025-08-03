def converter_types(value):
    try: 
        integer_value = int(value)
        float_value = float(value)
        string_value = str(value)
        
        return {
            "original": value,
            "integer": integer_value,
            "float": float_value,
            "string": string_value
        }
    
    except ValueError:
        return f"Não foi possível converter o {value} para int ou float."
    #Exemplos:
    
    print(converter_types("10"))
    print(converter_types("10.5"))
    print(converter_types("abc"))