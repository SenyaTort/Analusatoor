import glob
import os

f = open('kasutajad.txt', 'r')
print(dir(f))
f.close()

def leia_projektifailid():
    laiend = str(laiend).strip()
    if not laiend.startswith("."):
        laiend = "." + laiend
    return glob.glob(f"*{laiend}")

def analuusi_faili_sisu(failitee):
    ridade_arv = 0
    tuhjad_read = 0
    todo_fixme = 0

    with open(failitee, encoding="utf-8") as f:
        for rida in f:
            ridade_arv += 1

            if rida.strip() == "":
                tuhjad_read += 1

            todo_fixme += rida.count("TODO")
            todo_fixme += rida.count("FIXME")

    return {
        "ridade_arv": ridade_arv,
        "tuhjad_read": tuhjad_read,
        "todo_fixme": todo_fixme
    }

        
def loo_raporti_kataloog(nimi="Analüüsi_Raportid")->bool:
    """loomise funktsioon raportite kataloogi jaoks.
    kui kataloog ei eksisteeri, loob selle ja tagestab True.
    kui kataloog juba eksisteerib, tagastab False.
    nimi: kataloogi nimi vaikimisi "Analüüsi raportid").
    """
    nimi=input("Sisesta kataloogi nimi: ")
    if not os.path.exists(nimi):
        os.mkdir(nimi)
        return True
    return False

def leia_failid_algustahega(taht:str):
    """
    otsib praegusest kataloogist faile, mis algavad määratud tähega.
    täht: Algustäht
    """
    taht = input("Sisesta algustäht: ")
    return glob.glob(f"{taht}*.*")

def otsi_faili(faili_nimi, otsingu_tee="."):
    for juur, kaustad, failid in os.walk(otsingu_tee):
        if faili_nimi in failid:
            return os.path.join(juur, faili_nimi)
    return "Faili ei leitud"

otsitav_fail=input("Sisesta otsitava faili nimi (nt minu_fail.txt): ")
tulemus = otsi_faili(otsitav_fail)
print(tulemus)
