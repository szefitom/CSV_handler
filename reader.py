import sys
import csv

argumenty = sys.argv

if len(argumenty) < 3:
    print("Za mało argumentów.")
    sys.exit()

plik_wejsciowy = argumenty[1]
plik_wyjsciowy = argumenty[2]
zmiany = argumenty[3:]

dane = []

with open(plik_wejsciowy) as f:
    reader = csv.reader(f)
    for wiersz in reader:
        dane.append(wiersz[:])

for zmiana in zmiany:
    x_y_wartosc = zmiana.split(",")
    kolumna = int(x_y_wartosc[0])
    wiersz = int(x_y_wartosc[1])
    wartosc = x_y_wartosc[2]
    dane[wiersz][kolumna] = wartosc

print("Zawartość po zmianach:")
for wiersz in dane:
    print(",".join(wiersz))

with open(plik_wyjsciowy, mode="w", newline="") as f:
    writer = csv.writer(f)
    for wiersz in dane:
        writer.writerow(wiersz)