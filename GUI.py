from tkinter import *

class Gui():
    """Classe Interface Gráfica organizada com __init__"""
    x_pad = 5
    y_pad = 7
    width_entry = 40

    def __init__(self):
        self.window = Tk()
        self.window.wm_title("PYSql Versão 1")

        self.txtNome = StringVar()
        self.txtSobrenome = StringVar()
        self.txtEmail = StringVar()
        self.txtRG = StringVar()
        
        self.lnome = Label(self.window, text="NOME")
        self.lsobrenome = Label(self.window, text="SOBRENOME")
        self.lemail = Label(self.window, text="EMAIL")
        self.lrg = Label(self.window, text="RG")
        self.entNOME = Entry(self.window, textvariable=self.txtNome, width=self.width_entry)
        self.entSOBRENOME = Entry(self.window, textvariable=self.txtSobrenome, width=self.width_entry)
        self.entEMAIL = Entry(self.window, textvariable=self.txtEmail, width=self.width_entry)
        self.entRG = Entry(self.window, textvariable=self.txtRG, width=self.width_entry)

        
        self.listClientes = Listbox(self.window, width=100)
        self.scrollClientes = Scrollbar(self.window)
        self.btnInserir = Button(self.window, text="Inserir")
        self.btnViewAll = Button(self.window, text="Ver todos")
        self.btnBuscar = Button(self.window, text="Buscar")
        
        self.btnUpdate = Button(self.window, text="Atualizar selecionados")
        self.btnDel = Button(self.window, text="Deletar selecionados")
        self.btnClose = Button(self.window, text="Fechar", command=self.window.destroy)

        
        self.lnome.grid(row=0, column=0)
        self.lsobrenome.grid(row=1, column=0)
        self.lemail.grid(row=2, column=0)
        self.lrg.grid(row=3, column=0)
        self.entNOME.grid(row=0, column=1)
        self.entSOBRENOME.grid(row=1, column=1)
        self.entEMAIL.grid(row=2, column=1)
        self.entRG.grid(row=3, column=1)
        self.listClientes.grid(row=0, column=2, rowspan=10)
        self.scrollClientes.grid(row=0, column=6, rowspan=10, sticky='NS')
        self.btnViewAll.grid(row=4, column=0, columnspan=2)
        self.btnBuscar.grid(row=5, column=0, columnspan=2)
        self.btnInserir.grid(row=6, column=0, columnspan=2)
        self.btnUpdate.grid(row=7, column=0, columnspan=2)
        self.btnDel.grid(row=8, column=0, columnspan=2)
        self.btnClose.grid(row=9, column=0, columnspan=2)

        
        self.listClientes.configure(yscrollcommand=self.scrollClientes.set)
        self.scrollClientes.configure(command=self.listClientes.yview)

        
        self.estilizar_widgets()

    def estilizar_widgets(self):
        for child in self.window.winfo_children():
            w_class = child.__class__.__name__
            if w_class == "Button":
                child.grid_configure(sticky='WE', padx=self.x_pad, pady=self.y_pad)
            elif w_class == "Listbox":
                child.grid_configure(padx=(10, 0), pady=0, sticky='NS')
            elif w_class == "Scrollbar":
                child.grid_configure(padx=0, pady=0, sticky='NS')
            else:
                child.grid_configure(padx=self.x_pad, pady=self.y_pad, sticky='N')

    def run(self):
        self.window.mainloop()

if __name__ == "__main__":
    app = Gui()
    app.run()
