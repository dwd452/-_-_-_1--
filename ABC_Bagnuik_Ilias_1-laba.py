vvodpolz = input('введите 16ричное число: ')
simv= '0123456789ABCDEFabcdef'
T = True

for simvol in vvodpolz:
    if simvol not in simv:
        korrektno = False
        break

if T:
    shest = int(vvodpolz, 16)
    print('это допустимое 16ричное значение ')
else:
    print('это допустимое 16ричное значение ')
