import customtkinter as ctk
from datetime import datetime
from tkcalendar import DateEntry
import customtkinter as ctk

ctk.set_appearance_mode("light")
ctk.set_default_color_theme("blue")


class App(ctk.CTk):
    def __init__(self):
        super().__init__()

        self.title("OdontoPro - Sistema de Gerenciamento")
        self.geometry("1150x750")
        self.minsize(1000, 650)
        self.configure(fg_color="#F5F6FA")

        # Grid principal
        self.grid_columnconfigure(1, weight=1)
        self.grid_rowconfigure(0, weight=1)

        # ================= Sidebar =================
        self.sidebar = ctk.CTkFrame(
            self,
            width=240,
            corner_radius=0,
            fg_color="#FFFFFF",
            border_width=1,
            border_color="#E5E7EB"
        )
        self.sidebar.grid(row=0, column=0, sticky="nsew")
        self.sidebar.grid_propagate(False)

        # Logo / Nome
        ctk.CTkLabel(
            self.sidebar,
            text="OdontoPro",
            font=ctk.CTkFont(size=24, weight="bold"),
            text_color="#0d99c7"
        ).pack(pady=(40, 5))

        ctk.CTkLabel(
            self.sidebar,
            text="Clinical Management",
            font=ctk.CTkFont(size=11),
            text_color="#9CA3AF"
        ).pack(pady=(0, 30))

        # Menu
        self.buttons = {}
        self.menu_items = [
            ("▣  Painel", "painel"),
            ("🗓  Agenda", "agenda"),
            ("👤  Pacientes", "pacientes"),
            ("💰  Financeiro", "financeiro"),
            ("⚙  Configurações", "config"),
        ]

        for text, name in self.menu_items:
            self.buttons[name] = self.create_menu_button(text, name)

        # Sair
        ctk.CTkButton(
            self.sidebar,
            text="⎋  Sair do Sistema",
            fg_color="transparent",
            text_color="#EF4444",
            hover_color="#FEE2E2",
            font=ctk.CTkFont(size=13, weight="bold"),
            command=self.quit
        ).pack(side="bottom", fill="x", padx=20, pady=30)

        # ================= Área Principal =================
        self.container = ctk.CTkFrame(self, fg_color="transparent")
        self.container.grid(row=0, column=1, sticky="nsew", padx=30, pady=30)

        self.frames = {
            "painel": Painel(self.container),
            "agenda": Agenda(self.container),
            "pacientes": Pacientes(self.container),
            "financeiro": Financeiro(self.container),
            "config": Configuracoes(self.container),
        }

        self.current_frame = None
        self.show_frame("painel")

    def create_menu_button(self, text, name):
        btn = ctk.CTkButton(
            self.sidebar,
            text=text,
            anchor="w",
            fg_color="transparent",
            text_color="#4B5563",
            hover_color="#F0F9FF",
            height=46,
            corner_radius=10,
            font=ctk.CTkFont(size=14),
            command=lambda: self.show_frame(name)
        )
        btn.pack(fill="x", padx=16, pady=6)
        return btn

    def show_frame(self, name):
        if self.current_frame:
            self.current_frame.pack_forget()

        self.current_frame = self.frames[name]
        self.current_frame.pack(expand=True, fill="both")
        self.update_active_button(name)

    def update_active_button(self, active):
        for name, btn in self.buttons.items():
            if name == active:
                btn.configure(
                    fg_color="#0d99c7",
                    text_color="white",
                    hover_color="#0b86af"
                )
            else:
                btn.configure(
                    fg_color="transparent",
                    text_color="#4B5563",
                    hover_color="#F0F9FF"
                )


# ================= BASE DAS TELAS =================

class BaseScreen(ctk.CTkFrame):
    def __init__(self, parent, title):
        super().__init__(parent, fg_color="transparent")

        ctk.CTkLabel(
            self,
            text=title,
            font=ctk.CTkFont(size=28, weight="bold"),
            text_color="#1F2937"
        ).pack(anchor="w", pady=(0, 20))

        self.content_card = ctk.CTkFrame(
            self,
            fg_color="white",
            corner_radius=18,
            border_width=1,
            border_color="#E5E7EB"
        )
        self.content_card.pack(expand=True, fill="both")


# ================= TELAS =================

class Painel(BaseScreen):
    def __init__(self, parent):
        super().__init__(parent, "Painel")

        dashboard = ctk.CTkFrame(self.content_card, fg_color="transparent")
        dashboard.pack(expand=True, fill="both", padx=25, pady=25)

        dashboard.grid_columnconfigure((0, 1), weight=1)

        # ---- Próximas Consultas ----
        consultas = ctk.CTkFrame(
            dashboard,
            fg_color="white",
            corner_radius=15,
            border_width=1,
            border_color="#E5E7EB"
        )
        consultas.grid(row=0, column=0, sticky="nsew", padx=(0, 15))

        ctk.CTkLabel(
            consultas,
            text="Próximas Consultas",
            font=ctk.CTkFont(size=16, weight="bold")
        ).pack(anchor="w", padx=20, pady=15)

        dados = [
            ("Victor Araújo", "Hoje • 09:00"),
            ("Natália Silva", "Hoje • 12:00"),
            ("Hugo Pontes", "Hoje • 14:30"),
        ]

        for nome, horario in dados:
            row = ctk.CTkFrame(consultas, fg_color="transparent")
            row.pack(fill="x", padx=20, pady=8)

            ctk.CTkLabel(row, text=nome, font=ctk.CTkFont(weight="bold")).pack(anchor="w")
            ctk.CTkLabel(row, text=horario, text_color="#6B7280", font=ctk.CTkFont(size=12)).pack(anchor="w")

        # ---- Relatório ----
        relatorio = ctk.CTkFrame(
            dashboard,
            fg_color="white",
            corner_radius=15,
            border_width=1,
            border_color="#E5E7EB"
        )
        relatorio.grid(row=0, column=1, sticky="nsew", padx=(15, 0))

        ctk.CTkLabel(
            relatorio,
            text="Relatório",
            font=ctk.CTkFont(size=16, weight="bold")
        ).pack(anchor="w", padx=20, pady=15)

        progresso = ctk.CTkProgressBar(
            relatorio,
            width=220,
            height=14,
            progress_color="#FACC15"
        )
        progresso.set(0.92)
        progresso.pack(pady=25)

        ctk.CTkLabel(
            relatorio,
            text="92% de comparecimento",
            font=ctk.CTkFont(size=14, weight="bold")
        ).pack(pady=(0, 10))

        legendas = [
            ("Agendados", "#22C55E"),
            ("Atendidos", "#FACC15"),
            ("Primeira vez", "#0EA5E9"),
            ("Faltas", "#A78BFA"),
        ]

        for texto, cor in legendas:
            item = ctk.CTkFrame(relatorio, fg_color="transparent")
            item.pack(anchor="w", padx=20, pady=4)

            ctk.CTkLabel(item, text="●", text_color=cor).pack(side="left")
            ctk.CTkLabel(item, text=f" {texto}", text_color="#374151").pack(side="left")



class Financeiro(BaseScreen):
    def __init__(self, parent):
        super().__init__(parent, "Financeiro")

        # ================= DADOS COM DATA =================
        self.registros = [
            {"nome": "Dr. João", "valor": 3200, "tipo": "entrada", "data": "01/02/2026"},
            {"nome": "Dra. Sintia", "valor": 2100, "tipo": "entrada", "data": "05/02/2026"},
            {"nome": "Dr. Pedro", "valor": 2600, "tipo": "entrada", "data": "10/02/2026"},
            {"nome": "Dr. Saulo", "valor": 4100, "tipo": "entrada", "data": "18/02/2026"},
            {"nome": "Aluguel", "valor": 2500, "tipo": "despesa", "data": "03/02/2026"},
            {"nome": "Materiais", "valor": 1700, "tipo": "despesa", "data": "12/02/2026"},
        ]

        # ================= CONTAINER =================
        main = ctk.CTkFrame(self.content_card, fg_color="transparent")
        main.pack(fill="both", expand=True, padx=25, pady=25)
        main.grid_columnconfigure((0, 1), weight=1)

        # ================= BLOCO ESQUERDO =================
        left = ctk.CTkFrame(main, fg_color="transparent")
        left.grid(row=0, column=0, sticky="nsew", padx=(0, 15))

        ctk.CTkLabel(left, text="Relatórios Financeiros",
                     font=ctk.CTkFont(size=18, weight="bold")).pack(anchor="w")

        # ================= FILTRO DATA =================
        filtro = ctk.CTkFrame(left, fg_color="transparent")
        filtro.pack(anchor="w", pady=15)

        ctk.CTkLabel(filtro, text="De:").pack(side="left")
        self.data_inicio = DateEntry(filtro, width=12, date_pattern="dd/mm/yyyy")
        self.data_inicio.pack(side="left", padx=10)

        ctk.CTkLabel(filtro, text="Até:").pack(side="left")
        self.data_fim = DateEntry(filtro, width=12, date_pattern="dd/mm/yyyy")
        self.data_fim.pack(side="left", padx=10)

        ctk.CTkButton(
            filtro,
            text="Filtrar",
            command=self.aplicar_filtro
        ).pack(side="left", padx=10)

        # ================= CARD FATURAMENTO =================
        self.lbl_faturamento = self.criar_card(left, "Faturamento Total", "#0EA5E9")
        self.lbl_despesas = self.criar_card(left, "Despesas", "#EF4444")
        self.lbl_lucro = self.criar_card(left, "Lucro Líquido", "#22C55E")

        # ================= BLOCO DIREITO =================
        self.chart = ctk.CTkFrame(main, fg_color="#FFFFFF", corner_radius=15)
        self.chart.grid(row=0, column=1, sticky="nsew")

        self.atualizar_dashboard(self.registros)

    # =================================================

    def aplicar_filtro(self):
        inicio = self.data_inicio.get_date()
        fim = self.data_fim.get_date()

        filtrados = []

        for r in self.registros:
            data = datetime.strptime(r["data"], "%d/%m/%Y")
            if inicio <= data <= fim:
                filtrados.append(r)

        self.atualizar_dashboard(filtrados)

    # =================================================

    def atualizar_dashboard(self, registros):

        entradas = sum(r["valor"] for r in registros if r["tipo"] == "entrada")
        despesas = sum(r["valor"] for r in registros if r["tipo"] == "despesa")
        lucro = entradas - despesas

        self.lbl_faturamento.configure(text=f"R$ {entradas}")
        self.lbl_despesas.configure(text=f"R$ {despesas}")
        self.lbl_lucro.configure(text=f"R$ {lucro}")

        for w in self.chart.winfo_children():
            w.destroy()

        for r in registros:
            if r["tipo"] == "entrada":
                row = ctk.CTkFrame(self.chart)
                row.pack(fill="x", padx=20, pady=8)

                ctk.CTkLabel(row, text=r["nome"], width=100).pack(side="left")

                bar = ctk.CTkProgressBar(row, width=180)
                bar.set(r["valor"] / entradas if entradas else 0)
                bar.pack(side="left", padx=10)

                ctk.CTkLabel(row, text=f"R$ {r['valor']}").pack(side="left")

    # =================================================

    def criar_card(self, parent, titulo, cor):
        card = ctk.CTkFrame(parent, fg_color="#FFFFFF", corner_radius=15)
        card.pack(fill="x", pady=8)

        ctk.CTkLabel(card, text=titulo, text_color="#6B7280")\
            .pack(anchor="w", padx=20, pady=(15, 0))

        lbl = ctk.CTkLabel(
            card,
            text="R$ 0",
            font=ctk.CTkFont(size=26, weight="bold"),
            text_color=cor
        )
        lbl.pack(anchor="w", padx=20, pady=(0, 15))

        return lbl

class Agenda(BaseScreen):
    def __init__(self, parent):
        super().__init__(parent, "Agenda")
        ctk.CTkLabel(self.content_card, text="Agenda em desenvolvimento…", font=ctk.CTkFont(size=14)).pack(pady=40)


class Pacientes(BaseScreen):
    def __init__(self, parent):
        super().__init__(parent, "Pacientes")

        top = ctk.CTkFrame(self.content_card, fg_color="transparent")
        top.pack(fill="x", padx=25, pady=25)

        ctk.CTkEntry(top, placeholder_text="Buscar paciente...", width=350, height=42).pack(side="left")
        ctk.CTkButton(
            top,
            text="Novo Paciente +",
            fg_color="#22C55E",
            hover_color="#16A34A",
            height=42
        ).pack(side="right")


class Configuracoes(BaseScreen):
    def __init__(self, parent):
        super().__init__(parent, "Configurações")
        ctk.CTkLabel(self.content_card, text="Configurações do sistema.", font=ctk.CTkFont(size=14)).pack(pady=40)


if __name__ == "__main__":
    app = App()
    app.mainloop()
