import random
import string
from tkinter import *
from tkinter import messagebox, ttk
from PIL import Image, ImageTk

co0 = "#ffffff"
co1 = "#1e1e1e"
co2 = "#f05a43"
co3 = "#2d2d2d"
co4 = "#aaaaaa"

janela = Tk()
janela.title("Gerador de Senhas")
janela.geometry("295x390")
janela.configure(bg=co1)

frame_cima = Frame(janela, width=295, height=50, bg=co1, relief="flat")
frame_cima.grid(row=0, column=0, sticky=NSEW)

frame_baixo = Frame(janela, width=295, height=340, bg=co3, relief="flat")
frame_baixo.grid(row=1, column=0, sticky=NSEW)

img = Image.open("senha1.png")
img = img.resize((30, 30), Image.Resampling.LANCZOS)
img_logo = ImageTk.PhotoImage(img)

app_nome = Label(
    frame_cima,
    text="GERADOR DE SENHAS",
    image=img_logo,
    compound=LEFT,
    padx=10,
    font=("Ivy 16 bold"),
    bg=co1,
    fg=co0
)
app_nome.place(x=10, y=10)

estilo = ttk.Style(janela)
estilo.theme_use("clam")


# Funções principais
def criar_senha():
    try:
        tamanho = int(spin_comprimento.get())
        if tamanho < 1:
            raise ValueError
    except ValueError:
        messagebox.showerror("Erro", "Por favor, selecione um comprimento válido.")
        return

    # Monta a lista de caracteres conforme as opções marcadas
    caracteres = ""

    if estado_maiusculas.get():
        caracteres += string.ascii_uppercase

    if estado_minusculas.get():
        caracteres += string.ascii_lowercase

    if estado_numeros.get():
        caracteres += string.digits

    if estado_especiais.get():
        caracteres += string.punctuation

    # Verifica se ao menos uma opção foi selecionada
    if not caracteres:
        messagebox.showwarning(
            "Aviso",
            "Selecione pelo menos uma opção de caractere!"
        )
        return

    senha = "".join(random.choice(caracteres) for _ in range(tamanho))

    app_senha.delete(0, END)
    app_senha.insert(0, senha)


# Copia a senha para a área de transferência
def copiar_senha():
    senha = app_senha.get()

    if senha and senha != "Clique em Gerar":
        janela.clipboard_clear()
        janela.clipboard_append(senha)
        messagebox.showinfo(
            "Sucesso",
            "Senha copiada para a área de transferência!"
        )
    else:
        messagebox.showwarning(
            "Aviso",
            "Não há nenhuma senha para copiar."
        )


app_senha = Entry(
    frame_baixo,
    width=22,
    justify="center",
    font=("Ivy 14 bold"),
    relief="solid",
    fg=co0,
    bg=co1
)
app_senha.insert(0, "Clique em Gerar")
app_senha.place(x=15, y=15)

lbl_comprimento = Label(
    frame_baixo,
    text="Quantidade de caracteres",
    font=("Ivy 10 bold"),
    bg=co3,
    fg=co4
)
lbl_comprimento.place(x=15, y=60)

spin_comprimento = Spinbox(
    frame_baixo,
    from_=1,
    to=30,
    width=5,
    font=("Ivy 10 bold"),
    justify="center",
    fg=co0,
    bg=co1,
    buttonbackground=co3
)
spin_comprimento.delete(0, END)
spin_comprimento.insert(0, "8")
spin_comprimento.place(x=220, y=60)

estado_maiusculas = BooleanVar(value=True)
estado_minusculas = BooleanVar(value=True)
estado_numeros = BooleanVar(value=True)
estado_especiais = BooleanVar(value=False)

chk_maiusculas = Checkbutton(
    frame_baixo,
    text="Letras Maiúsculas (ABC)",
    variable=estado_maiusculas,
    font=("Ivy 10"),
    bg=co3,
    fg=co0,
    activebackground=co3,
    activeforeground=co0,
    selectcolor=co1
)
chk_maiusculas.place(x=15, y=100)

chk_minusculas = Checkbutton(
    frame_baixo,
    text="Letras Minúsculas (abc)",
    variable=estado_minusculas,
    font=("Ivy 10"),
    bg=co3,
    fg=co0,
    activebackground=co3,
    activeforeground=co0,
    selectcolor=co1
)
chk_minusculas.place(x=15, y=130)

chk_numeros = Checkbutton(
    frame_baixo,
    text="Incluir Números (0-9)",
    variable=estado_numeros,
    font=("Ivy 10"),
    bg=co3,
    fg=co0,
    activebackground=co3,
    activeforeground=co0,
    selectcolor=co1
)
chk_numeros.place(x=15, y=160)

chk_especiais = Checkbutton(
    frame_baixo,
    text="Caracteres Especiais (!@#)",
    variable=estado_especiais,
    font=("Ivy 10"),
    bg=co3,
    fg=co0,
    activebackground=co3,
    activeforeground=co0,
    selectcolor=co1
)
chk_especiais.place(x=15, y=190)

btn_gerar = Button(
    frame_baixo,
    text="Gerar Senha",
    command=criar_senha,
    width=28,
    height=1,
    font=("Ivy 10 bold"),
    bg=co2,
    fg=co0,
    relief="raised",
    overrelief="ridge",
    cursor="hand2"
)
btn_gerar.place(x=25, y=240)

btn_copiar = Button(
    frame_baixo,
    text="Copiar",
    command=copiar_senha,
    width=10,
    height=1,
    font=("Ivy 10 bold"),
    bg=co1,
    fg=co0,
    relief="raised",
    overrelief="ridge",
    cursor="hand2"
)
btn_copiar.place(x=95, y=285)

janela.mainloop()