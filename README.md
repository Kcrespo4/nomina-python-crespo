Sistema de Nómina Mensual en Python
Asignatura: Programación I – Unidad 2  
Autor y propietario del proyecto: Kevin Joel Crespo Valencia  
Repositorio público: https://github.com/Kcrespo4/nomina-python-crespo
Descripción
Programa de consola que solicita los datos de un empleado, valida una cédula ecuatoriana y calcula ingresos, descuentos y sueldo neto mensual.
Requisitos
Python 3 instalado.
Windows, macOS o Linux.
Ejecución
Windows: `py nomina.py`
macOS/Linux: `python3 nomina.py`
Datos solicitados
Nombre del empleado.
Cédula ecuatoriana.
Cargo.
Sueldo base mensual.
Horas extras.
Bonificación.
Anticipos o préstamos.
Reglas y cálculos implementados
Cédula de 10 dígitos, provincia permitida (01–24 o 30), tercer dígito menor que 6 y dígito verificador.
Valor hora = sueldo base / 240.
Pago de horas extra = horas × valor hora × 1,5.
Total de ingresos = sueldo base + pago de horas extra + bono.
Aporte personal IESS = 9,45 % del total de ingresos.
Total de descuentos = aporte IESS + anticipos.
Sueldo neto = total de ingresos − total de descuentos.
Clasificación del sueldo neto: bajo (menos de $500), medio (de $500 a $1.000) y alto (más de $1.000).
Colaboradores previstos / invitados
Los siguientes usuarios fueron indicados para colaborar en el repositorio. La invitación debe enviarse desde Configuración (Settings) → Collaborators y cada persona debe aceptarla. Esta lista no confirma que las invitaciones hayan sido aceptadas ni que se hayan realizado commits.
Usuario GitHub	Estado de invitación	Mejora realizada	Enlace al commit
`darioibanez`	Pendiente de confirmar	Pendiente de realizar	Pendiente
`jusaltos-ops`	Pendiente de confirmar	Pendiente de realizar	Pendiente
`gajaramillo-web`	Pendiente de confirmar	Pendiente de realizar	Pendiente
Importante: actualizar esta tabla únicamente después de que cada colaborador haya aceptado la invitación y realizado una mejora real. Añadir el enlace al commit correspondiente; no inventar contribuciones ni enlaces.
Evidencias de ejecución
Agregar capturas auténticas de:
Ejecución con datos válidos y recibo de nómina.
Rechazo de una cédula inválida.
Validaciones de entradas numéricas y rangos.
No incluir cédulas reales ni otros datos personales en el repositorio público.
Generar ejecutable en Windows
```bash
py -m pip install pyinstaller
py -m PyInstaller --onefile nomina.py
```
El ejecutable se encontrará en `dist/nomina.exe`. No subir las carpetas `build` ni `dist` al repositorio; entregar el ejecutable comprimido por separado si así lo solicita la actividad.
Historial de cambios
Registrar aquí los cambios efectivamente incorporados, el usuario que los realizó y el enlace verificable al commit.
