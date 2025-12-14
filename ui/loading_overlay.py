# ui/loading_overlay.py
import customtkinter as ctk


class LoadingOverlay(ctk.CTkFrame):
    def __init__(self, parent):
        super().__init__(parent)

        self.configure(fg_color="#020617")
        self.place(relx=0, rely=0, relwidth=1, relheight=1)
        self.place_forget()

        box = ctk.CTkFrame(
            self,
            corner_radius=16,
            fg_color="#020617",
            border_width=1,
            border_color="#1e293b",
        )
        box.place(relx=0.5, rely=0.5, anchor="center")

        self.title = ctk.CTkLabel(
            box,
            text="Loading market data...",
            font=ctk.CTkFont(size=16, weight="bold"),
            text_color="#e5e7eb",
        )
        self.title.pack(padx=32, pady=(24, 8))

        self.sub = ctk.CTkLabel(
            box,
            text="Please wait",
            font=ctk.CTkFont(size=12),
            text_color="#94a3b8",
        )
        self.sub.pack(padx=32, pady=(0, 24))

    # -------------------------
    # Public API
    # -------------------------
    def show(self, text=None):
        if text:
            self.title.configure(text=text)
        self.place(relx=0, rely=0, relwidth=1, relheight=1)
        self.lift()

    def hide(self):
        self.place_forget()
