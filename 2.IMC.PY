#Calculando IMC
print("====BEM VINDO AO VERIFICADOR DE IMC====")
import tkinter as tk
from tkinter import messagebox
from tkinter import font

class CalculadoraIMC:
    def __init__(self, janela):
        self.janela = janela
        self.janela.title("Calculadora de IMC")
        self.janela.geometry("550x700")
        self.janela.configure(bg="#f0f0f0")
        
        # Fonte personalizada
        fonte_titulo = font.Font(family="Arial", size=18, weight="bold")
        fonte_label = font.Font(family="Arial", size=12)
        fonte_botao = font.Font(family="Arial", size=11, weight="bold")
        fonte_resultado = font.Font(family="Arial", size=16, weight="bold")
        
        # Título
        titulo = tk.Label(
            self.janela,
            text="Calculadora de IMC",
            font=fonte_titulo,
            bg="#f0f0f0",
            fg="#D32F2F"
        )
        titulo.pack(pady=25)
        
        # Frame para entrada de dados
        frame_entrada = tk.Frame(self.janela, bg="#ffffff", relief="solid", borderwidth=1)
        frame_entrada.pack(pady=15, padx=25, fill="x")
        
        # Peso
        tk.Label(
            frame_entrada,
            text="Peso (kg):",
            font=fonte_label,
            bg="#ffffff",
            fg="#333"
        ).pack(anchor="w", pady=(15, 8), padx=20)
        
        frame_peso = tk.Frame(frame_entrada, bg="#ffffff")
        frame_peso.pack(anchor="w", padx=20, pady=(0, 15))
        
        self.entrada_peso = tk.Entry(
            frame_peso,
            font=font.Font(family="Arial", size=12),
            width=20,
            relief="solid",
            borderwidth=1
        )
        self.entrada_peso.pack(side="left", padx=(0, 10))
        
        tk.Label(
            frame_peso,
            text="kg",
            font=fonte_label,
            bg="#ffffff",
            fg="#666"
        ).pack(side="left")
        
        # Altura
        tk.Label(
            frame_entrada,
            text="Altura (m):",
            font=fonte_label,
            bg="#ffffff",
            fg="#333"
        ).pack(anchor="w", pady=(0, 8), padx=20)
        
        frame_altura = tk.Frame(frame_entrada, bg="#ffffff")
        frame_altura.pack(anchor="w", padx=20, pady=(0, 20))
        
        self.entrada_altura = tk.Entry(
            frame_altura,
            font=font.Font(family="Arial", size=12),
            width=20,
            relief="solid",
            borderwidth=1
        )
        self.entrada_altura.pack(side="left", padx=(0, 10))
        
        tk.Label(
            frame_altura,
            text="m (ex: 1.75)",
            font=fonte_label,
            bg="#ffffff",
            fg="#666"
        ).pack(side="left")
        
        # Frame para botões
        frame_botoes = tk.Frame(self.janela, bg="#f0f0f0")
        frame_botoes.pack(pady=20, fill="x", padx=25)
        
        # Botão Calcular
        btn_calcular = tk.Button(
            frame_botoes,
            text="Calcular IMC",
            font=fonte_botao,
            bg="#D32F2F",
            fg="white",
            padx=20,
            pady=12,
            cursor="hand2",
            command=self.calcular_imc
        )
        btn_calcular.pack(side="left", padx=5, fill="x", expand=True)
        
        # Botão Limpar
        btn_limpar = tk.Button(
            frame_botoes,
            text="Limpar",
            font=fonte_botao,
            bg="#757575",
            fg="white",
            padx=20,
            pady=12,
            cursor="hand2",
            command=self.limpar_campos
        )
        btn_limpar.pack(side="left", padx=5, fill="x", expand=True)
        
        # Frame para resultado
        frame_resultado_container = tk.Frame(self.janela, bg="#f0f0f0")
        frame_resultado_container.pack(pady=10, padx=25, fill="both", expand=True)
        
        tk.Label(
            frame_resultado_container,
            text="Resultado",
            font=font.Font(family="Arial", size=12, weight="bold"),
            bg="#f0f0f0",
            fg="#D32F2F"
        ).pack(anchor="w", pady=(0, 10))
        
        # Frame principal do resultado
        frame_resultado = tk.Frame(frame_resultado_container, bg="#ffffff", relief="solid", borderwidth=1)
        frame_resultado.pack(fill="both", expand=True)
        
        # Label para IMC
        self.imc_label = tk.Label(
            frame_resultado,
            text="IMC: --",
            font=fonte_resultado,
            bg="#ffffff",
            fg="#999",
            pady=15
        )
        self.imc_label.pack(fill="x")
        
        # Label para classificação
        self.classificacao_label = tk.Label(
            frame_resultado,
            text="Classificação: Aguardando dados...",
            font=font.Font(family="Arial", size=13, weight="bold"),
            bg="#ffffff",
            fg="#999"
        )
        self.classificacao_label.pack(fill="x", pady=10)
        
        # Frame separador
        separador = tk.Frame(frame_resultado, height=2, bg="#E0E0E0")
        separador.pack(fill="x")
        
        # Text widget para detalhes
        self.resultado_text = tk.Text(
            frame_resultado,
            font=font.Font(family="Courier", size=10),
            height=10,
            width=55,
            relief="flat",
            state="disabled",
            bg="#f9f9f9",
            padx=15,
            pady=15,
            wrap="word"
        )
        self.resultado_text.pack(pady=10, padx=10, fill="both", expand=True)
    
    def calcular_imc(self):
        try:
            # Obter valores
            peso_str = self.entrada_peso.get().strip()
            altura_str = self.entrada_altura.get().strip()
            
            if not peso_str or not altura_str:
                messagebox.showerror("Erro", "Por favor, preencha todos os campos!")
                return
            
            peso = float(peso_str)
            altura = float(altura_str)
            
            # Validar valores
            if peso <= 0:
                messagebox.showerror("Erro", "O peso deve ser maior que 0!")
                return
            
            if altura <= 0 or altura > 2.5:
                messagebox.showerror("Erro", "A altura deve estar entre 0 e 2.5 metros!")
                return
            
            # Calcular IMC
            imc = peso / (altura ** 2)
            imc_arredondado = round(imc, 2)
            
            # Classificar IMC
            if imc < 18.5:
                classificacao = "Abaixo do peso"
                emoji = "⚠️"
                cor = "#FF9800"
                descricao_saude = "Pode indicar desnutrição"
                recomendacao = "Procure um nutricionista"
            elif imc < 25:
                classificacao = "Peso normal"
                emoji = "✅"
                cor = "#4CAF50"
                descricao_saude = "Peso saudável"
                recomendacao = "Mantenha os hábitos saudáveis"
            elif imc < 30:
                classificacao = "Sobrepeso"
                emoji = "⚠️"
                cor = "#FFC107"
                descricao_saude = "Acima do peso ideal"
                recomendacao = "Exercício e dieta recomendados"
            else:
                classificacao = "Obeso"
                emoji = "🚨"
                cor = "#F44336"
                descricao_saude = "Pode indicar risco à saúde"
                recomendacao = "Consulte um profissional de saúde"
            
            # Atualizar labels
            self.imc_label.config(
                text=f"IMC: {imc_arredondado}",
                fg=cor
            )
            
            self.classificacao_label.config(
                text=f"{emoji} {classificacao}",
                fg=cor
            )
            
            # Atualizar resultado text
            self.resultado_text.config(state="normal")
            self.resultado_text.delete(1.0, tk.END)
            
            resultado = f"""
DADOS INSERIDOS:
{'='*50}
Peso: {peso:.2f} kg
Altura: {altura:.2f} m

CÁLCULO:
{'='*50}
IMC = Peso / (Altura)²
IMC = {peso:.2f} / ({altura:.2f})²
IMC = {imc_arredondado}

AVALIAÇÃO:
{'='*50}
Classificação: {classificacao}
Status: {descricao_saude}
Recomendação: {recomendacao}

TABELA DE REFERÊNCIA:
{'='*50}
< 18,5: Abaixo do peso
18,5 - 24,9: Peso normal
25,0 - 29,9: Sobrepeso
≥ 30,0: Obeso
"""
            self.resultado_text.insert(tk.END, resultado)
            self.resultado_text.config(state="disabled")
            
        except ValueError:
            messagebox.showerror("Erro", "Por favor, insira valores numéricos válidos!")
    
    def limpar_campos(self):
        self.entrada_peso.delete(0, tk.END)
        self.entrada_altura.delete(0, tk.END)
        self.imc_label.config(
            text="IMC: --",
            fg="#999"
        )
        self.classificacao_label.config(
            text="Classificação: Aguardando dados...",
            fg="#999"
        )
        self.resultado_text.config(state="normal")
        self.resultado_text.delete(1.0, tk.END)
        self.resultado_text.config(state="disabled")
        self.entrada_peso.focus()

# Criar janela principal
if __name__ == "__main__":
    janela = tk.Tk()
    app = CalculadoraIMC(janela)
    janela.mainloop()