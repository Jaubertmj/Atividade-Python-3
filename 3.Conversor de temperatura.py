#Calculando temperatura
print("BEM VINDO AO CONVERSOR DE TEMPERATURA")
import tkinter as tk
from tkinter import messagebox
from tkinter import font
from tkinter import ttk

class ConversorTemperatura:
    def __init__(self, janela):
        self.janela = janela
        self.janela.title("Conversor de Temperatura")
        self.janela.geometry("600x750")
        self.janela.configure(bg="#f0f0f0")
        
        # Fonte personalizada
        fonte_titulo = font.Font(family="Arial", size=18, weight="bold")
        fonte_label = font.Font(family="Arial", size=11)
        fonte_botao = font.Font(family="Arial", size=11, weight="bold")
        fonte_resultado = font.Font(family="Arial", size=14, weight="bold")
        
        # Título
        titulo = tk.Label(
            self.janela,
            text="Conversor de Temperatura",
            font=fonte_titulo,
            bg="#f0f0f0",
            fg="#1565C0"
        )
        titulo.pack(pady=25)
        
        # Frame para entrada de dados
        frame_entrada = tk.Frame(self.janela, bg="#ffffff", relief="solid", borderwidth=1)
        frame_entrada.pack(pady=15, padx=25, fill="x")
        
        # Temperatura
        tk.Label(
            frame_entrada,
            text="Temperatura:",
            font=fonte_label,
            bg="#ffffff",
            fg="#333"
        ).pack(anchor="w", pady=(15, 8), padx=20)
        
        frame_temp = tk.Frame(frame_entrada, bg="#ffffff")
        frame_temp.pack(anchor="w", padx=20, pady=(0, 15))
        
        self.entrada_temperatura = tk.Entry(
            frame_temp,
            font=font.Font(family="Arial", size=12),
            width=15,
            relief="solid",
            borderwidth=1
        )
        self.entrada_temperatura.pack(side="left", padx=(0, 10))
        
        tk.Label(
            frame_temp,
            text="(ex: 25.5)",
            font=fonte_label,
            bg="#ffffff",
            fg="#666"
        ).pack(side="left")
        
        # Unidade de origem
        tk.Label(
            frame_entrada,
            text="Unidade de Origem:",
            font=fonte_label,
            bg="#ffffff",
            fg="#333"
        ).pack(anchor="w", pady=(0, 8), padx=20)
        
        self.combo_origem = ttk.Combobox(
            frame_entrada,
            values=["Celsius (°C)", "Fahrenheit (°F)", "Kelvin (K)"],
            state="readonly",
            font=fonte_label,
            width=22
        )
        self.combo_origem.set("Celsius (°C)")
        self.combo_origem.pack(anchor="w", padx=20, pady=(0, 15))
        
        # Unidade de destino
        tk.Label(
            frame_entrada,
            text="Converter Para:",
            font=fonte_label,
            bg="#ffffff",
            fg="#333"
        ).pack(anchor="w", pady=(0, 8), padx=20)
        
        self.combo_destino = ttk.Combobox(
            frame_entrada,
            values=["Celsius (°C)", "Fahrenheit (°F)", "Kelvin (K)"],
            state="readonly",
            font=fonte_label,
            width=22
        )
        self.combo_destino.set("Fahrenheit (°F)")
        self.combo_destino.pack(anchor="w", padx=20, pady=(0, 20))
        
        # Frame para botões
        frame_botoes = tk.Frame(self.janela, bg="#f0f0f0")
        frame_botoes.pack(pady=20, fill="x", padx=25)
        
        # Botão Converter
        btn_converter = tk.Button(
            frame_botoes,
            text="Converter",
            font=fonte_botao,
            bg="#1565C0",
            fg="white",
            padx=20,
            pady=12,
            cursor="hand2",
            command=self.converter_temperatura
        )
        btn_converter.pack(side="left", padx=5, fill="x", expand=True)
        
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
            text="Resultado da Conversão",
            font=font.Font(family="Arial", size=12, weight="bold"),
            bg="#f0f0f0",
            fg="#1565C0"
        ).pack(anchor="w", pady=(0, 10))
        
        # Frame principal do resultado
        frame_resultado = tk.Frame(frame_resultado_container, bg="#ffffff", relief="solid", borderwidth=1)
        frame_resultado.pack(fill="both", expand=True)
        
        # Label para conversão principal
        self.conversao_label = tk.Label(
            frame_resultado,
            text="Aguardando conversão...",
            font=fonte_resultado,
            bg="#ffffff",
            fg="#999",
            pady=15
        )
        self.conversao_label.pack(fill="x")
        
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
    
    def converter_temperatura(self):
        try:
            # Obter valores
            temp_str = self.entrada_temperatura.get().strip()
            
            if not temp_str:
                messagebox.showerror("Erro", "Por favor, insira uma temperatura!")
                return
            
            temperatura = float(temp_str)
            
            # Obter unidades
            origem = self.combo_origem.get().split()[0]
            destino = self.combo_destino.get().split()[0]
            
            # Validar temperatura
            if origem == "Kelvin" and temperatura < 0:
                messagebox.showerror("Erro", "A temperatura em Kelvin não pode ser negativa!")
                return
            
            # Converter para Celsius (padrão intermediário)
            if origem == "Celsius":
                temp_celsius = temperatura
            elif origem == "Fahrenheit":
                temp_celsius = (temperatura - 32) * 5/9
            else:  # Kelvin
                temp_celsius = temperatura - 273.15
            
            # Converter de Celsius para unidade destino
            if destino == "Celsius":
                temperatura_convertida = temp_celsius
                simbolo_destino = "°C"
            elif destino == "Fahrenheit":
                temperatura_convertida = (temp_celsius * 9/5) + 32
                simbolo_destino = "°F"
            else:  # Kelvin
                temperatura_convertida = temp_celsius + 273.15
                simbolo_destino = "K"
            
            # Arredondar para 2 casas decimais
            temperatura_convertida = round(temperatura_convertida, 2)
            
            # Obter símbolo de origem
            simbolo_origem = "°C" if origem == "Celsius" else ("°F" if origem == "Fahrenheit" else "K")
            
            # Determinar emoji baseado na temperatura
            if temp_celsius < 0:
                emoji = "🥶"
                descricao = "Muito frio"
            elif temp_celsius < 15:
                emoji = "❄️"
                descricao = "Frio"
            elif temp_celsius < 25:
                emoji = "😊"
                descricao = "Temperatura agradável"
            elif temp_celsius < 35:
                emoji = "☀️"
                descricao = "Quente"
            else:
                emoji = "🔥"
                descricao = "Muito quente"
            
            # Atualizar label de conversão
            self.conversao_label.config(
                text=f"{temperatura}{simbolo_origem} = {temperatura_convertida}{simbolo_destino}",
                fg="#1565C0"
            )
            
            # Atualizar resultado text
            self.resultado_text.config(state="normal")
            self.resultado_text.delete(1.0, tk.END)
            
            resultado = f"""
DADOS DA CONVERSÃO:
{'='*55}
Temperatura Original: {temperatura} {simbolo_origem}
Unidade de Origem: {origem}
Unidade de Destino: {destino}

RESULTADO:
{'='*55}
{temperatura} {simbolo_origem} = {temperatura_convertida} {simbolo_destino}

ANÁLISE DA TEMPERATURA:
{'='*55}
Equivalente em Celsius: {temp_celsius:.2f} °C
Descrição: {emoji} {descricao}

CONVERSÕES COMPLETAS:
{'='*55}
Celsius: {temp_celsius:.2f} °C
Fahrenheit: {(temp_celsius * 9/5) + 32:.2f} °F
Kelvin: {temp_celsius + 273.15:.2f} K

FÓRMULAS UTILIZADAS:
{'='*55}
°C → °F: (°C × 9/5) + 32
°C → K: °C + 273.15
°F → °C: (°F - 32) × 5/9
K → °C: K - 273.15
"""
            self.resultado_text.insert(tk.END, resultado)
            self.resultado_text.config(state="disabled")
            
        except ValueError:
            messagebox.showerror("Erro", "Por favor, insira um valor numérico válido!")
    
    def limpar_campos(self):
        self.entrada_temperatura.delete(0, tk.END)
        self.combo_origem.set("Celsius (°C)")
        self.combo_destino.set("Fahrenheit (°F)")
        self.conversao_label.config(
            text="Aguardando conversão...",
            fg="#999"
        )
        self.resultado_text.config(state="normal")
        self.resultado_text.delete(1.0, tk.END)
        self.resultado_text.config(state="disabled")
        self.entrada_temperatura.focus()

# Criar janela principal
if __name__ == "__main__":
    janela = tk.Tk()
    app = ConversorTemperatura(janela)
    janela.mainloop()