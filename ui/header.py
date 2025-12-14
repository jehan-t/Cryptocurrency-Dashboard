import customtkinter as ctk


class Header(ctk.CTkFrame):
    def __init__(self, parent, symbol="BTCUSDT"):
        super().__init__(parent, corner_radius=16)

        self.configure(fg_color="#020617")  # darker than bg

        self.grid_columnconfigure(0, weight=1)
        self.grid_columnconfigure(1, weight=0)

        # Left: Title + Symbol
        left = ctk.CTkFrame(self, fg_color="transparent")
        left.grid(row=0, column=0, sticky="w", padx=20, pady=16)

        self.title_label = ctk.CTkLabel(
            left,
            text="CRYPTO DASHBOARD",
            font=ctk.CTkFont(size=20, weight="bold"),
            text_color="#e5e7eb"
        )
        self.title_label.pack(anchor="w")

        self.symbol_label = ctk.CTkLabel(
            left,
            text="Real-time Monitoring",
            font=ctk.CTkFont(size=14),
            text_color="#94a3b8"
        )
        self.symbol_label.pack(anchor="w")

        # Right: Status
        self.status_label = ctk.CTkLabel(
            self,
            text="● LIVE",
            font=ctk.CTkFont(size=14, weight="bold"),
            text_color="#22c55e"
        )
        self.status_label.grid(row=0, column=1, sticky="e", padx=20)

    # -----------------------------
    # Public API
    # -----------------------------

    def set_symbol(self, symbol: str):
        # self.symbol_label.configure(text=symbol)
        pass

    def set_status(self, text: str, color: str):
        # self.status_label.configure(text=text, text_color=color)
        pass
