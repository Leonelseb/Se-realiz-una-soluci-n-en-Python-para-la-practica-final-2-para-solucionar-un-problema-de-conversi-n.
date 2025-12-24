while True:
    # Paso 1: Solicitar al usuario las medidas de la pieza del mueble en cms
    medida_cms = float(input("Por favor ingresar las medidas de la pieza del mueble (en cms): "))


    # Paso 2: Convertir las medidas de centimetros a pulgadas
    medida_pulgadas = medida_cms / 2.54


    # Paso 3: Mostrar las medidas convertidad a pulgadas al usuario

    print("Las medidas en pulgadas de la pieza ingresada son: ", medida_pulgadas)

    if input("¿Desea realizar otra conversión? s/n").lower() != 's':
        break