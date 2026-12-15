# Sistema de nómina mensual - Programación I, Unidad 2
# Autor: Kevin Joel Crespo Valencia

def validar_cedula(cedula):
    """Valida longitud, provincia, tercer dígito y dígito verificador."""
    if len(cedula) != 10 or not cedula.isdigit():
        return False

    provincia = int(cedula[:2])
    tercer_digito = int(cedula[2])

    if not (1 <= provincia <= 24 or provincia == 30):
        return False
    if tercer_digito >= 6:
        return False

    coeficientes = [2, 1, 2, 1, 2, 1, 2, 1, 2]
    suma = 0

    for posicion in range(9):
        producto = int(cedula[posicion]) * coeficientes[posicion]
        if producto > 9:
            producto -= 9
        suma += producto

    residuo = suma % 10
    digito_verificador = 0 if residuo == 0 else 10 - residuo
    return digito_verificador == int(cedula[9])


def leer_decimal(mensaje, minimo=0):
    while True:
        try:
            valor = float(input(mensaje))
            if valor < minimo:
                print(f"Error: el valor debe ser mayor o igual a {minimo}.")
                continue
            return valor
        except ValueError:
            print("Error: ingrese un valor numérico válido.")


def leer_entero(mensaje, minimo=0, maximo=None):
    while True:
        try:
            valor = int(input(mensaje))
            if valor < minimo or (maximo is not None and valor > maximo):
                limite = f" y no superar {maximo}" if maximo is not None else ""
                print(f"Error: el valor debe ser mayor o igual a {minimo}{limite}.")
                continue
            return valor
        except ValueError:
            print("Error: ingrese un número entero válido.")


def main():
    print("=" * 52)
    print("          SISTEMA DE NÓMINA MENSUAL")
    print("=" * 52)

    nombre = input("Nombre del empleado: ").strip()

    #VALIDA QUE ELCAMPO NOMBRE NO QUEDE VACIO 
    while not nombre:
        print("El nombre no puede estar vacío.")
        nombre = input("Nombre del empleado: ").strip()

    #VALIDA QUE QUE ELCAMPO NOMBRE SOLO SEA TEXTO
    while not nombre.replace(" ", "").isalpha():
        print("El nombre solo debe contener letras. Intente nuevamente.")
        nombre = input("Nombre del empleado: ").strip()

    cedula = input("Número de cédula: ").strip()
    if not validar_cedula(cedula):
        print("Cédula ecuatoriana inválida. No se realizará el cálculo.")
        return

    cargo = input("Cargo: ").strip()
    sueldo_base = leer_decimal("Sueldo base mensual (USD): ", 0.01)
    horas_extra = leer_entero("Horas extra trabajadas (0 a 60): ", 0, 60)
    bono = leer_decimal("Bono adicional (USD): ", 0)
    anticipos = leer_decimal("Anticipos o préstamos a descontar (USD): ", 0)

    # Cálculo de ingresos y descuentos según la guía de la actividad.
    valor_hora = sueldo_base / 240
    pago_horas_extra = horas_extra * valor_hora * 1.5
    total_ingresos = sueldo_base + pago_horas_extra + bono
    aporte_iess = total_ingresos * 0.0945
    total_descuentos = aporte_iess + anticipos

    if anticipos > total_ingresos:
        print("Error: los anticipos no pueden superar el total de ingresos.")
        return

    sueldo_neto = total_ingresos - total_descuentos

    if sueldo_neto < 500:
        rango = "Rango bajo"
    elif sueldo_neto <= 1000:
        rango = "Rango medio"
    else:
        rango = "Rango alto"

    print("\n" + "=" * 52)
    print("                 RECIBO DE PAGO")
    print("=" * 52)
    print(f"Empleado:                  {nombre}")
    print(f"Cédula:                    {cedula}")
    print(f"Cargo:                     {cargo}")
    print("-" * 52)
    print("INGRESOS")
    print(f"Sueldo base:              $ {sueldo_base:,.2f}")
    print(f"Pago de horas extra:      $ {pago_horas_extra:,.2f}")
    print(f"Bono adicional:           $ {bono:,.2f}")
    print(f"TOTAL INGRESOS:           $ {total_ingresos:,.2f}")
    print("-" * 52)
    print("DESCUENTOS")
    print(f"Aporte personal IESS 9.45%: $ {aporte_iess:,.2f}")
    print(f"Anticipos/préstamos:       $ {anticipos:,.2f}")
    print(f"TOTAL DESCUENTOS:          $ {total_descuentos:,.2f}")
    print("-" * 52)
    print(f"SUELDO NETO A RECIBIR:     $ {sueldo_neto:,.2f}")
    print(f"Clasificación:             {rango}")
    print("=" * 52)


if __name__ == "__main__":
    main()
