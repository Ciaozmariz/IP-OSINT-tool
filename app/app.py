import tkinter as tk
import socket
import webbrowser # Questa è la libreria che apre il browser



def mostra_ip():
    hostname = socket.gethostname()
    # E ricaviamo l'indirizzo IP locale
    ip_address = socket.gethostbyname(hostname)
    
    label_risultato.config(text=f"Il tuo IP è: {ip_address}")

finestra = tk.Tk()
finestra.title("Il mio IP Checker")
finestra.geometry("300x200")
finestra.configure(bg="green")

try: finestra.iconbitmap("tool.ico")
except: pass

menu_destro = tk.Frame(finestra, bg="gray", width=100)
menu_destro.pack(side=tk.RIGHT, fill=tk.Y) # fill=tk.Y lo fa allungare in verticale

label_risultato = tk.Label(finestra, text="TOOL", bg="black", fg="green", font=("Courier", 12))
label_risultato.pack(pady=50, padx=20)

bottone = tk.Button(finestra, text="Scopri il mio IP", command=mostra_ip)
bottone.pack(pady=20)

label_risultato = tk.Label(finestra, text="")
label_risultato.pack()

def cerca_osint():
    # Qui prenderemo il nome da un campo di testo (che aggiungeremo)
    nome_utente = campo_input.get() 
    
    url = f"https://github.com/{nome_utente}"
    webbrowser.open(url)
    label_risultato.config(text=f"Cerco {nome_utente} su GitHub...")

campo_input = tk.Entry(finestra, bg="white")
campo_input.pack(pady=10)

btn_osint = tk.Button(menu_destro, text="OSINT GitHub", command=cerca_osint, width=15)
btn_osint.pack(pady=10)

finestra.mainloop()
