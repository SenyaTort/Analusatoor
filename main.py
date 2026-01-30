import Analüsator

print("Tere tulemast analüsaatori programmi!")
print("Vali tegevus:")
print("1 - leia projektifailid")
print("2 - analuusi_faili_sisu")
print("3 - loo raporti kataloog")
print("4 - leia failid algustähega")
print("5 - otsi_faili")
print("6 - välju")
valik = input("Sisesta valik (1-6): ")
while True:
    if valik == "1":
        Analüsator.leia_projektifailid()
    elif valik == "2":
        Analüsator.analuusi_faili_sisu(str)
    elif valik == "3":
        Analüsator.loo_raporti_kataloog()
    elif valik == "4":
        Analüsator.leia_failid_algustahega(str)
    elif valik == "5":
        Analüsator.otsi_faili(str)
    elif valik == "6":
        print("Programmist väljumine. Head aega!")
        break
    else:
        print("Vale valik. Palun proovi uuesti.")
