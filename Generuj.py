from re import split
from tkinter import messagebox
import pandas as pd
# Do losowych imion, nazwisk
from faker import Faker
fake = Faker()
# Do pesli
from random_pesel import RandomPESEL
pesel = RandomPESEL()

# Do interfejsu graficznego
from tkinter import *
from tkinter import ttk, filedialog
from tkinter.messagebox import showinfo

import random
randomGenerator = random.Random()

_NUM_USERS = 100
fakeData = {}
def GenerujLosowe():
    global fakeData
    fakeData = {
        "imie": [],
        "nazwisko": [],
        "PESEL": []
    }

    try:
        # Zapytaj gdzie zapisac
        file = getFilePath()
        
        for _ in range(_NUM_USERS):
            # czy kobieta  czy mezczyzna
            nextIsMale = randomGenerator.randrange(0, 1)
            
            # Imie i nazwisko mężczyzny albo kobiety [imie, nazwisko]
            nextImieNazwisko = (fake.name_male() if nextIsMale else fake.name_female()).split(" ")
            # Pobierz imie
            nextImie = nextImieNazwisko[0]
            # Pobierz nazwisko
            nextSurname = nextImieNazwisko[1]
            # Stworz pesel
            nextPesel = str(pesel.generate(gender=('m' if nextIsMale else 'f')))
            # Zamien pierwsza cyfr
            # nextPesel = '1' + nextPesel[1:]
    
            fakeData["imie"].append(nextImie)
            fakeData["nazwisko"].append(nextSurname)
            fakeData["PESEL"].append(nextPesel)
    
        df = pd.DataFrame(fakeData, dtype=str)
    
        # Upewnienie, ze pesel zaczynajacy sie od 0 poprawnie sie zapisze !
        df["PESEL"] = df["PESEL"].astype(str)
    
        df.to_csv(file,index=False)
        showinfo("Sukses", f"Zapisano losowe dane do pliku {file}")
    except:
        messagebox.showerror("Err", "Coś poszło nie tak !")

root = None
file_path = None
frm = None
wygenerowano = False

# Get file name to save to 
def getFilePath() -> str:
    # Open and return file path
    return filedialog.asksaveasfilename(title = "Save as", filetypes = [("csv files", ".csv")])

if __name__ == "__main__":
    root = Tk()

    # Główny grid
    frm = ttk.Frame(root, padding=10)
    frm.grid()
    ttk.Label(frm, text="Generate data").grid(column=0, row=0)
    ttk.Button(frm, text="Generate", command=GenerujLosowe).grid(column=1, row=0)
    ttk.Button(frm, text="Quit", command=root.destroy).grid(column=0, row=1)
    # selectFileNameButton = ttk.Button(frm, text = "Save file as", command = get_file_path).grid(column=2, row=0)   
    
    root.mainloop()
