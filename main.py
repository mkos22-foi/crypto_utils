from customtkinter import *
import customtkinter
from utils import *
from CTkMessagebox import CTkMessagebox

def spremi_poruku():
    tekst = entPoruka.get()

    if not tekst.strip():
        CTkMessagebox(title="Pogreška", message="Potrebno je unijeti tekst prije pohrane!", icon="warning", option_1="OK",
                      width=650, height=400,
                      font=("Ubuntu", 30, "bold"))
        return
    

    with open("poruka.txt", "w", encoding="utf-8") as f:
        f.write(tekst)

    CTkMessagebox(title="Uspjeh", message="Poruka je uspješno pohranjena u 'poruka.txt'.", icon="check", option_1="OK",
                  width=650, height=400,
                  font=("Ubuntu", 30, "bold"))


customtkinter.set_appearance_mode("Dark")
customtkinter.set_default_color_theme("dark-blue")

root = customtkinter.CTk()
root.title('Napredni operacijski sustavi')
root.geometry('1700x1200')
root.resizable(False, False)



root.grid_columnconfigure(0, weight=1)
root.grid_columnconfigure(1, weight=1)
root.grid_columnconfigure(2, weight=1)


# --- Naslov
lblNaslov = customtkinter.CTkLabel(root, text="DIGITALNI POTPIS", 
                                   font=("Ubuntu", 125, "bold"), text_color="white")
lblNaslov.grid(row=0, column=0, columnspan=3, pady=100)
# --- Kraj naslova


## --- Stvaranje ključeva
btnTajni = customtkinter.CTkButton(root, text="Stvori tajni ključ", 
                                   width=320, height=70, 
                                   font=("Ubuntu", 30, "bold"), 
                                   command=genTK)
btnTajni.grid(row=1, column=0)

btnJavni = customtkinter.CTkButton(root, text="Stvori javni ključ", 
                                   width=320, height=70, 
                                   font=("Ubuntu", 30, "bold"), 
                                   command=genJK)
btnJavni.grid(row=1, column=1)

btnPrivatni = customtkinter.CTkButton(root, text="Stvori privatni ključ", 
                                      width=320, height=70, 
                                      font=("Ubuntu", 30, "bold"), 
                                      command=genPK)
btnPrivatni.grid(row=1, column=2)
## --- Kraj stvatanja ključeva 


# --- Unos poruke za kriptiranje i dekriptiranje
entPoruka = customtkinter.CTkEntry(root, placeholder_text="Unesite poruku", 
                                   height=70, width=880, 
                                   font=("Ubuntu", 30))

entPoruka.grid(row=2, column=0, columnspan=2, pady=70)

btnPospremi = customtkinter.CTkButton(root, text="Pohrani datoteku", 
                                      height=70, width=320, 
                                      font=("Ubuntu", 30, "bold"), 
                                      command=spremi_poruku)
btnPospremi.grid(row=2, column=2, pady=70)
# --- Kraj unosa poruke za kriptiranje i dektriptiranje


# --- Simetrično kriptiranje
btnSkriptiraj = customtkinter.CTkButton(root, text="Kriptiraj", 
                                        width=320, height=70, 
                                        font=("Ubuntu", 30, "bold"), 
                                        command=sim_kr)
btnSkriptiraj.grid(row=3, column=0, pady=15)

lblSimetricno = customtkinter.CTkLabel(root, text="Simetrično", 
                                       font=("Ubuntu", 40, "bold"))
lblSimetricno.grid(row=3, column=1, pady=15)

btnSdekriptiraj = customtkinter.CTkButton(root, text="Dekriptiraj", 
                                          width=320, height=70, 
                                          font=("Ubuntu", 30, "bold"), 
                                          command=sim_dekr)
btnSdekriptiraj.grid(row=3, column=2, pady=15)
# --- Kraj simetričnog kriptiranja


# --- Asimetrično kriptiranje
btnAkriptiraj = customtkinter.CTkButton(root, text="Kriptiraj", 
                                        width=320, height=70, 
                                        font=("Ubuntu", 30, "bold"), 
                                        command=asim_kr)
btnAkriptiraj.grid(row=4, column=0, pady=15)

lblSimetricno = customtkinter.CTkLabel(root, text="Asimetrično", 
                                       font=("Ubuntu", 40, "bold"))
lblSimetricno.grid(row=4, column=1, pady=15)

btnAdekriptiraj = customtkinter.CTkButton(root, text="Dekriptiraj", 
                                          width=320, height=70, 
                                          font=("Ubuntu", 30, "bold"), 
                                          command=asim_dekr)
btnAdekriptiraj.grid(row=4, column=2, pady=15)
# --- Kraj asimetričnog kriptiranja


# --- Izračunavanje sažetka
btnSazetak = customtkinter.CTkButton(root, text="Izračunavanje sažetka", 
                                     width=1455, height=70, 
                                     font=("Ubuntu", 40, "bold"), 
                                     command=hashFile)
btnSazetak.grid(row=5, column=0, columnspan=3, pady=70)
# --- Kraj izračunavanja sažetka


# --- Digitalni potpis
btnDigPot = customtkinter.CTkButton(root, text="Digitalno potpisivanje", 
                                    width=320, height=70, 
                                    font=("Ubuntu", 25, "bold"), 
                                    command=dPotpis)
btnDigPot.grid(row=6, column=0)

btnPDigPot = customtkinter.CTkButton(root, text="Provjera digitalnog potpisa", 
                                     width=320, height=70, 
                                     font=("Ubuntu", 25, "bold"), 
                                     command=checkSign)
btnPDigPot.grid(row=6, column=2)
# --- Kraj digitalnog potpisa

root.mainloop()
