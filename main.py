# Import das bibliotecas
import tkinter as tk
from tkinter import messagebox

# Criação da classe
class JogoDaVelha:

    # Inicialização da classe e seus atributos
    def __init__(self, raiz):
        self.raiz = raiz
        self.raiz.title("Jogo da Velha")

        self.jogador_atual = "X"
        self.tabuleiro = [""] * 9
        self.botoes = []

        self.criar_interface()

    # Método para criar a interface
    def criar_interface(self):
        # Legenda do turno
        self.rotulo_turno = tk.Label(
            self.raiz,
            text="Jogador 1 marque!",
            font=("Arial", 16)
        )
        self.rotulo_turno.grid(row=0, column=0, columnspan=3, pady=10)

        # Criar botões do tabuleiro
        for i in range(9):
            botao = tk.Button(
                self.raiz,
                text="",
                font=("Arial", 24),
                width=5,
                height=2,
                command=lambda i=i: self.fazer_jogada(i)
            )

            botao.grid(row=(i // 3) + 1, column=i % 3)
            self.botoes.append(botao)

    # Método para fazer uma jogada
    def fazer_jogada(self, indice):
        if self.tabuleiro[indice] == "":
            # Marca a jogada no tabuleiro
            self.tabuleiro[indice] = self.jogador_atual
            self.botoes[indice].config(text=self.jogador_atual)

            # Verifica se houve vitória ou empate
            combinacao_vencedora = self.verificar_vitoria()
            if combinacao_vencedora:

                for indice in combinacao_vencedora:
                    self.botoes[indice].config(bg="lightgreen")

                jogador = "Jogador 1" if self.jogador_atual == "X" else "Jogador 2"
                messagebox.showinfo("Fim de jogo", f"{jogador} venceu!")
                self.reiniciar_jogo()

            elif "" not in self.tabuleiro:

                for botao in self.botoes:
                    botao.config(bg="lightyellow")
                    
                messagebox.showinfo("Fim de jogo", "Empate!")
                self.reiniciar_jogo()

            else:
                self.trocar_jogador()

    # Método para trocar o jogador
    def trocar_jogador(self):
        if self.jogador_atual == "X":
            self.jogador_atual = "O"
            self.rotulo_turno.config(text="Jogador 2 marque!")
        else:
            self.jogador_atual = "X"
            self.rotulo_turno.config(text="Jogador 1 marque!")

    # Método para verificar se houve vitória
    def verificar_vitoria(self):
        combinacoes_vitoria = [
            (0,1,2),(3,4,5),(6,7,8),
            (0,3,6),(1,4,7),(2,5,8),
            (0,4,8),(2,4,6)
        ]

        for a, b, c in combinacoes_vitoria:
            if self.tabuleiro[a] == self.tabuleiro[b] == self.tabuleiro[c] != "":
                return (a, b, c)

        return None

    # Método para reiniciar o jogo
    def reiniciar_jogo(self):
        self.tabuleiro = [""] * 9
        self.jogador_atual = "X"

        self.rotulo_turno.config(text="Jogador 1 marque!")

        for botao in self.botoes:
            botao.config(text="", bg="SystemButtonFace")

# Execução do programa
if __name__ == "__main__":
    raiz = tk.Tk()
    jogo = JogoDaVelha(raiz)
    raiz.mainloop()