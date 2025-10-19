#Verificando ano bissexto
print("===BEM VINDO AO CONSULTOR DE ANO BISSEXTO===")
import tkinter as tk
from tkinter import messagebox
from tkinter import font

class VerificadorBissexto:
    def __init__(self, janela):
        self.janela = janela
        self.janela.title("Verificador de Ano Bissexto")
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
            text="Verificador de Ano Bissexto",
            font=fonte_titulo,
            bg="#f0f0f0",
            fg="#00897B"
        )
        titulo.pack(pady=25)
        
        # Frame para entrada de dados
        frame_entrada = tk.Frame(self.janela, bg="#ffffff", relief="solid", borderwidth=1)
        frame_entrada.pack(pady=15, padx=25, fill="x")
        
        # Ano
        tk.Label(
            frame_entrada,
            text="Digite o Ano:",
            font=fonte_label,
            bg="#ffffff",
            fg="#333"
        ).pack(anchor="w", pady=(15, 10), padx=20)
        
        frame_ano = tk.Frame(frame_entrada, bg="#ffffff")
        frame_ano.pack(anchor="w", padx=20, pady=(0, 20))
        
        self.entrada_ano = tk.Entry(
            frame_ano,
            font=font.Font(family="Arial", size=14, weight="bold"),
            width=18,
            relief="solid",
            borderwidth=2,
            justify="center"
        )
        self.entrada_ano.pack(side="left", padx=(0, 10))
        self.entrada_ano.bind("<Return>", lambda e: self.verificar_bissexto())
        
        tk.Label(
            frame_ano,
            text="(ex: 2024)",
            font=fonte_label,
            bg="#ffffff",
            fg="#666"
        ).pack(side="left")
        
        # Frame para botões
        frame_botoes = tk.Frame(self.janela, bg="#f0f0f0")
        frame_botoes.pack(pady=20, fill="x", padx=25)
        
        # Botão Verificar
        btn_verificar = tk.Button(
            frame_botoes,
            text="Verificar",
            font=fonte_botao,
            bg="#00897B",
            fg="white",
            padx=20,
            pady=12,
            cursor="hand2",
            command=self.verificar_bissexto
        )
        btn_verificar.pack(side="left", padx=5, fill="x", expand=True)
        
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
            text="Resultado da Verificação",
            font=font.Font(family="Arial", size=12, weight="bold"),
            bg="#f0f0f0",
            fg="#00897B"
        ).pack(anchor="w", pady=(0, 10))
        
        # Frame principal do resultado
        frame_resultado = tk.Frame(frame_resultado_container, bg="#ffffff", relief="solid", borderwidth=1)
        frame_resultado.pack(fill="both", expand=True)
        
        # Label para resultado principal
        self.resultado_principal = tk.Label(
            frame_resultado,
            text="Aguardando entrada...",
            font=fonte_resultado,
            bg="#ffffff",
            fg="#999",
            pady=15
        )
        self.resultado_principal.pack(fill="x")
        
        # Frame separador
        separador = tk.Frame(frame_resultado, height=2, bg="#E0E0E0")
        separador.pack(fill="x")
        
        # Text widget para detalhes
        self.resultado_text = tk.Text(
            frame_resultado,
            font=font.Font(family="Courier", size=10),
            height=12,
            width=60,
            relief="flat",
            state="disabled",
            bg="#f9f9f9",
            padx=15,
            pady=15,
            wrap="word"
        )
        self.resultado_text.pack(pady=10, padx=10, fill="both", expand=True)
    
    def is_bissexto(self, ano):
        """Verifica se um ano é bissexto"""
        if ano % 400 == 0:
            return True
        if ano % 100 == 0:
            return False
        if ano % 4 == 0:
            return True
        return False
    
    def verificar_bissexto(self):
        try:
            # Obter valor do ano
            ano_str = self.entrada_ano.get().strip()
            
            if not ano_str:
                messagebox.showerror("Erro", "Por favor, insira um ano!")
                return
            
            ano = int(ano_str)
            
            # Validar ano
            if ano < 1:
                messagebox.showerror("Erro", "O ano deve ser maior que 0!")
                return
            
            if ano > 9999:
                messagebox.showerror("Erro", "Por favor, insira um ano válido!")
                return
            
            # Verificar se é bissexto
            bissexto = self.is_bissexto(ano)
            
            # Determinar resultado
            if bissexto:
                resultado = "É um Ano Bissexto"
                emoji = "📅"
                cor = "#4CAF50"
                dias = 366
            else:
                resultado = "NÃO é um Ano Bissexto"
                emoji = "📆"
                cor = "#E53935"
                dias = 365
            
            # Determinar o motivo
            if ano % 400 == 0:
                motivo = f"Divisível por 400"
                regra_aplicada = "Ano centenário divisível por 400 → BISSEXTO"
            elif ano % 100 == 0:
                motivo = f"Divisível por 100 (não por 400)"
                regra_aplicada = "Ano centenário não divisível por 400 → NÃO BISSEXTO"
            elif ano % 4 == 0:
                motivo = f"Divisível por 4 (não centenário)"
                regra_aplicada = "Divisível por 4 e não centenário → BISSEXTO"
            else:
                motivo = f"Não divisível por 4"
                regra_aplicada = "Não divisível por 4 → NÃO BISSEXTO"
            
            # Próximo bissexto
            proximo_bissexto = ano
            while not self.is_bissexto(proximo_bissexto + 1):
                proximo_bissexto += 1
            proximo_bissexto += 1
            
            # Bissexto anterior
            bissexto_anterior = ano
            while not self.is_bissexto(bissexto_anterior - 1):
                bissexto_anterior -= 1
            bissexto_anterior -= 1
            
            # Atualizar label principal
            self.resultado_principal.config(
                text=f"{emoji} {resultado}",
                fg=cor
            )
            
            # Atualizar resultado text
            self.resultado_text.config(state="normal")
            self.resultado_text.delete(1.0, tk.END)
            
            resultado_detalhado = f"""
ANO ANALISADO:
{'='*50}
Ano: {ano}
Status: {resultado}
Dias no ano: {dias}

ANÁLISE DA REGRA:
{'='*50}
Motivo: {motivo}
Regra Aplicada: {regra_aplicada}

VERIFICAÇÕES:
{'='*50}
÷ 400? {ano % 400 == 0}
÷ 100? {ano % 100 == 0}
÷ 4? {ano % 4 == 0}

ANOS PRÓXIMOS:
{'='*50}
Bissexto Anterior: {bissexto_anterior}
Próximo Bissexto: {proximo_bissexto}

REGRAS DO ANO BISSEXTO:
{'='*50}
1. Divisível por 4 → BISSEXTO
2. EXCETO se divisível por 100 → NÃO BISSEXTO
3. EXCETO SE divisível por 400 → BISSEXTO
"""
            self.resultado_text.insert(tk.END, resultado_detalhado)
            self.resultado_text.config(state="disabled")
            
        except ValueError:
            messagebox.showerror("Erro", "Por favor, insira um valor numérico inteiro válido!")
    
    def limpar_campos(self):
        self.entrada_ano.delete(0, tk.END)
        self.resultado_principal.config(
            text="Aguardando entrada...",
            fg="#999"
        )
        self.resultado_text.config(state="normal")
        self.resultado_text.delete(1.0, tk.END)
        self.resultado_text.config(state="disabled")
        self.entrada_ano.focus()

# Criar janela principal
if __name__ == "__main__":
    janela = tk.Tk()
    app = VerificadorBissexto(janela)
    janela.mainloop()