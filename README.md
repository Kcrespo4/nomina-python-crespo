# Sistema de Nómina Mensual en Python

**Asignatura:** Programación I – Unidad 2  
**Autor y propietario del proyecto:** Kevin Joel Crespo Valencia  
**Repositorio:** https://github.com/users/Kcrespo4/projects/1

## Descripción
Programa de consola que registra los datos de un empleado, valida una cédula ecuatoriana y calcula ingresos, descuentos y sueldo neto mensual.

## Requisitos
- Python 3 instalado.
- Sistema operativo Windows, macOS o Linux.

## Ejecución
- Windows: `py nomina.py`
- macOS/Linux: `python3 nomina.py`

## Reglas implementadas
- Cédula de 10 dígitos, provincia permitida, tercer dígito menor que 6 y dígito verificador.
- Valor hora = sueldo base / 240.
- Horas extra = horas × valor hora × 1,5.
- Ingresos = sueldo base + horas extra + bono.
- Aporte personal IESS = 9,45 % de los ingresos.
- Descuentos = IESS + anticipos.
- Sueldo neto = ingresos − descuentos.
- Clasificación: menor de $500 (bajo), de $500 a $1.000 (medio), mayor de $1.000 (alto).

## Colaboradores
Los colaboradores deben ser invitados desde **Settings → Collaborators** del repositorio. Completar los usuarios de GitHub y registrar únicamente mejoras que hayan sido realizadas y aceptadas mediante commits.

| Colaborador | Usuario GitHub | Mejora realizada | Commit |
|---|---|---|---|
| Patricia Rocío Chancusig Thonson | Pendiente | Pendiente de realizar | Pendiente |
| Keisha Aylin Crespo Chancusig | Pendiente | Pendiente de realizar | Pendiente |
| Zoe Maite Crespo Chancusig | Pendiente | Pendiente de realizar | Pendiente |

## Evidencia de ejecución
Insertar aquí una captura real del recibo generado en la terminal.

## Generar ejecutable (Windows)
```bash
py -m pip install pyinstaller
py -m PyInstaller --onefile nomina.py
```
El ejecutable se encontrará en `dist/nomina.exe`. No subir las carpetas `build` ni `dist` al repositorio.

## Historial de cambios
Registrar aquí las mejoras verificadas, el nombre del colaborador y el enlace al commit correspondiente. No registrar commits que no existan.
