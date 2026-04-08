import datetime


mi_hora = datetime.time(17,25)
print(type(mi_hora))
print(mi_hora)

mi_dia = datetime.date(2025,10,17)
print(mi_dia.ctime())
#sin importar el contenido del objeto, imprimirá el día de hoy
print(mi_dia.today())

from datetime import datetime, date
mi_fecha = datetime(2025, 5 , 12, 22, 10, 15, 2500)
print(mi_fecha)

mi_fecha = mi_fecha.replace(month=10)
print(mi_fecha)

nacimiento = date(1995, 3, 5)
defuncion = date(2095, 6, 19)
vida = defuncion - nacimiento

print(vida)

despierta = datetime(2022, 10, 5, 7, 30)
duerme = datetime(2022, 10, 5, 23, 45)

vigilia = duerme - despierta
print(vigilia)
