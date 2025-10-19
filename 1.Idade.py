#classificador de idade
print("====BEM VINDO AO SEU CLASSIFICADOR DE IDADES====")
import tkinter as tk
from tkinter import messagebox
from tkinter import font

class ClassificadorIdade:
    def __init__(self, janela):
        self.janela = janela
        self.janela.title("Classificador de Idade")
        self.janela.geometry("500x600")
        self.janela.configure(bg="#f0f0f0")
        
        # Fonte personalizada
        fonte_titulo = font.Font(family="Arial", size=18, weight="bold")
        fonte_label = font.Font(family="Arial", size=12)
        fonte_botao = font.Font(family="Arial", size=11, weight="bold")
        fonte_resultado = font.Font(family="Arial", size=14, weight="bold")
        
        # Título
        titulo = tk.Label(
            self.janela,
            text="Classificador de Idade",
            font=fonte_titulo,
            bg="#f0f0f0",
            fg="#2E7D32"
        )
        titulo.pack(pady=30)
        
        # Frame para entrada de dados
        frame_entrada = tk.Frame(self.janela, bg="#ffffff", relief="solid", borderwidth=1)
        frame_entrada.pack(pady=15, padx=25, fill="x")
        
        # Label da idade
        tk.Label(
            frame_entrada,
            text="Digite sua idade:",
            font=fonte_label,
            bg="#ffffff",
            fg="#333"
        ).pack(anchor="w", pady=(15, 10), padx=20)
        
        # Entry para idade
        frame_input = tk.Frame(frame_entrada, bg="#ffffff")
        frame_input.pack(anchor="w", padx=20, pady=(0, 20))
        
        self.entrada_idade = tk.Entry(
            frame_input,
            font=font.Font(family="Arial", size=16, weight="bold"),
            width=15,
            relief="solid",
            borderwidth=2,
            justify="center"
        )
        self.entrada_idade.pack(side="left", padx=(0, 10))
        self.entrada_idade.bind("<Return>", lambda e: self.classificar_idade())
        
        # Label anos
        tk.Label(
            frame_input,
            text="anos",
            font=fonte_label,
            bg="#ffffff",
            fg="#666"
        ).pack(side="left")
        
        # Frame para botões
        frame_botoes = tk.Frame(self.janela, bg="#f0f0f0")
        frame_botoes.pack(pady=20, fill="x", padx=25)
        
        # Botão Classificar
        btn_classificar = tk.Button(
            frame_botoes,
            text="Classificar",
            font=fonte_botao,
            bg="#2E7D32",
            fg="white",
            padx=20,
            pady=12,
            cursor="hand2",
            command=self.classificar_idade
        )
        btn_classificar.pack(side="left", padx=5, fill="x", expand=True)
        
        # Botão Limpar
        btn_limpar = tk.Button(
            frame_botoes,
            text="Limpar",
            font=fonte_botao,
            bg="#E53935",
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
            text="Resultado da Classificação",
            font=font.Font(family="Arial", size=12, weight="bold"),
            bg="#f0f0f0",
            fg="#2E7D32"
        ).pack(anchor="w", pady=(0, 10))
        
        # Frame principal do resultado
        frame_resultado = tk.Frame(frame_resultado_container, bg="#ffffff", relief="solid", borderwidth=1)
        frame_resultado.pack(fill="both", expand=True)
        
        # Label para categoria
        self.categoria_label = tk.Label(
            frame_resultado,
            text="Aguardando entrada...",
            font=fonte_resultado,
            bg="#ffffff",
            fg="#999",
            pady=20
        )
        self.categoria_label.pack(fill="x")
        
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
    
    def classificar_idade(self):
        try:
            # Obter valor da idade
            idade_str = self.entrada_idade.get().strip()
            
            if not idade_str:
                messagebox.showerror("Erro", "Por favor, insira uma idade!")
                return
            
            idade = int(idade_str)
            
            # Validar idade
            if idade < 0:
                messagebox.showerror("Erro", "A idade não pode ser negativa!")
                return
            
            if idade > 150:
                messagebox.showerror("Erro", "Por favor, insira uma idade válida!")
                return
            
            # Classificar idade
            if idade <= 12:
                categoria = "Criança"
                emoji = "👶"
                cor = "#FF6B6B"
                descricao = "Faixa etária: 0 a 12 anos"
                características = """
Características:
• Educação primária
• Desenvolvimento cognitivo em progresso
• Dependência de responsáveis
• Proteção legal especial
"""
            elif idade <= 17:
                categoria = "Adolescente"
                emoji = "🧒"
                cor = "#4ECDC4"
                descricao = "Faixa etária: 13 a 17 anos"
                características = """
Características:
• Educação secundária
• Transição para maturidade
• Autonomia crescente
• Formação de identidade
"""
            elif idade <= 59:
                categoria = "Adulto"
                emoji = "👨"
                cor = "#45B7D1"
                descricao = "Faixa etária: 18 a 59 anos"
                características = """
Características:
• Plena capacidade legal
• Responsabilidades profissionais
• Auge da produtividade
• Independência total
"""
            else:
                categoria = "Idoso"
                emoji = "👴"
                cor = "#95E1D3"
                descricao = "Faixa etária: 60 anos ou mais"
                características = """
Características:
• Experiência de vida
• Direitos especiais de proteção
• Potencial produtivo
• Sabedoria acumulada
"""
            
            # Atualizar categoria label
            self.categoria_label.config(
                text=f"{emoji} {categoria} {emoji}",
                fg=cor
            )
            
            # Atualizar resultado text
            self.resultado_text.config(state="normal")
            self.resultado_text.delete(1.0, tk.END)
            
            resultado = f"""
DADOS PESSOAIS:
{'='*50}
Sua Idade: {idade} anos
{descricao}

CLASSIFICAÇÃO:
{'='*50}
Categoria: {categoria}
{características}
{'='*50}
"""
            self.resultado_text.insert(tk.END, resultado)
            self.resultado_text.config(state="disabled")
            
        except ValueError:
            messagebox.showerror("Erro", "Por favor, insira um número inteiro válido!")
    
    def limpar_campos(self):
        self.entrada_idade.delete(0, tk.END)
        self.categoria_label.config(
            text="Aguardando entrada...",
            fg="#999"
        )
        self.resultado_text.config(state="normal")
        self.resultado_text.delete(1.0, tk.END)
        self.resultado_text.config(state="disabled")
        self.entrada_idade.focus()

# Criar janela principal
if __name__ == "__main__":
    janela = tk.Tk()
    app = ClassificadorIdade(janela)
    janela.mainloop()