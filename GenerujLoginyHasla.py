from operator import index
from re import split
from tkinter import messagebox
import pandas as pd

# Do interfejsu graficznego
from tkinter import *
from tkinter import ttk, filedialog, simpledialog
from tkinter.messagebox import showinfo 

# Do decodowania polskich znakow z imienia i nazwiska
from unidecode import unidecode

def GenerujZCsv():
    try:
        # wczytaj plik csv
        csvFilePath = openFilePath()
        df = pd.read_csv(filepath_or_buffer=csvFilePath, converters={"PESEL": str})
    
        # Zapytaj o stanowisko
        position = simpledialog.askstring("Podaj stanowisko dla wszystkich osób", "Stanowisko: ")
        city = simpledialog.askstring("Podaj miejscowość dla wszystkich osób", "Miejscowość: ")
    
        def Login(row):
            name = str(row['imie'])
            surname = str(row['nazwisko'])
    
            name = name.lower()
            name = unidecode(name)
    
            surname = surname.lower()
            surname = surname.replace(" ", "-")
            surname = unidecode(surname)
    
            return f"{name}.{surname}@mojcosinus.pl"
        
        def Haslo(row):
            pesel = str(row['PESEL'])
    
            return f"Co${pesel[0]}{pesel[2]}{pesel[4]}{pesel[6]}{pesel[8]}{pesel[10]}"
        
        def FullName(row):
            return f"{row['imie']} {row['nazwisko']}"
    
        def AlternativeEmail(row):
            return f"{row['Login']}"
    
        def Position(row):
            return position
    
        def City(row):
            return city
    
        df['Login'] = df.apply(Login, axis=1)
        df['Hasło'] = df.apply(Haslo, axis=1)
        df['Wyświetlana Nazwa'] = df.apply(FullName, axis=1)
        df["Alternatywny email"] = df.apply(AlternativeEmail, axis=1)
        df["Stanowisko"] = df.apply(Position, axis=1)
        df["Miejscowość"] = df.apply(City, axis=1)
    
        saveToPath = getFilePath()
        df.to_csv(saveToPath, index=False)
        
        messagebox.showinfo("Succ", f"Wygenerowano loginy i hasła z podanego pliku csv: {csvFilePath} i zapisano do pliku: {saveToPath}.")
    except:
        messagebox.showerror("Err", "Coś poszło nie tak !")

def openFilePath() -> str:
    # Opens File path
    return filedialog.askopenfilename(title = "Open source file", filetypes = [("csv files", ".csv")])

# Get file name to save to 
def getFilePath() -> str:
    # Asks for file path 
    return filedialog.asksaveasfilename(title = "Save as", filetypes = [("csv files", ".csv")])

if __name__ == "__main__":
    root = Tk()

    # Główny grid
    frm = ttk.Frame(root, padding=10)
    frm.grid()
    ttk.Label(frm, text="Generuj Loginy i Hasla").grid(column=0, row=0)
    ttk.Button(frm, text="Generuj z pliku .csv", command=GenerujZCsv).grid(column=1, row=0)
    ttk.Button(frm, text="Quit", command=root.destroy).grid(column=0, row=1)
    # selectFileNameButton = ttk.Button(frm, text = "Save file as", command = get_file_path).grid(column=2, row=0)   
    
    root.mainloop()
