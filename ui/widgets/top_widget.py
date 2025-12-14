# ui/widgets/top_widget.py
import customtkinter as ctk


class TopWidget(ctk.CTkFrame):
    def __init__(self, parent):
        super().__init__(parent, corner_radius=14)
        self.configure(fg_color="#020617")

        # layout: content + divider columns
        for i in range(9):
            if i % 2 == 0:
                self.grid_columnconfigure(i, weight=1)
            else:
                self.grid_columnconfigure(i, weight=0)

        self.grid_rowconfigure(0, weight=0)
        self.grid_rowconfigure(1, weight=0)

        # helper
        def label(text, size, bold=False, color="#e5e7eb"):
            return ctk.CTkLabel(
                self,
                text=text,
                font=ctk.CTkFont(
                    size=size,
                    weight="bold" if bold else "normal"
                ),
                text_color=color,
            )

        # -------------------------------------------------
        # Column 0: Symbol
        # -------------------------------------------------
        self.symbol = label("--", 16, True)
        self.symbol.grid(row=0, column=0, sticky="w", padx=16, pady=(10, 2))

        label("SYMBOL", 11, color="#64748b").grid(
            row=1, column=0, sticky="w", padx=16, pady=(0, 10)
        )

        self._divider(1)

        # -------------------------------------------------
        # Column 2: Last Price
        # -------------------------------------------------
        self.price = label("--", 26, True)
        self.price.grid(row=0, column=2, sticky="w", padx=16, pady=(6, 0))

        label("LAST PRICE", 11, color="#64748b").grid(
            row=1, column=2, sticky="w", padx=16, pady=(0, 10)
        )

        self._divider(3)

        # -------------------------------------------------
        # Column 4: Change (24H)
        # -------------------------------------------------
        self.change_pct = label("--%", 20, True, "#64748b")
        self.change_pct.grid(
            row=0, column=4,
            sticky="w",
            padx=16,
            pady=(6, 0)
        )

        self.change_value = label("--", 20, False, "#64748b")
        self.change_value.grid(
            row=0, column=4,
            sticky="e",
            padx=(0, 16),
            pady=(10, 0)
        )

        label("CHANGE (24H)", 11, color="#64748b").grid(
            row=1, column=4, sticky="w", padx=16, pady=(2, 10)
        )

        self._divider(5)

        # -------------------------------------------------
        # Column 6: Volume (Quote)
        # -------------------------------------------------
        self.volume_value = label("--", 20, True)
        self.volume_value.grid(
            row=0, column=6, sticky="w", padx=16, pady=(10, 0)
        )

        label("VOLUME (24H, USDT)", 11, color="#64748b").grid(
            row=1, column=6, sticky="w", padx=16, pady=(2, 10)
        )

        self._divider(7)

        # -------------------------------------------------
        # Column 8: High / Low
        # -------------------------------------------------
        self.hl_value = label("-- / --", 20, True)
        self.hl_value.grid(
            row=0, column=8, sticky="w", padx=16, pady=(10, 0)
        )

        label("HIGH / LOW (24H)", 11, color="#64748b").grid(
            row=1, column=8, sticky="w", padx=16, pady=(2, 10)
        )

    # -------------------------------------------------
    # Divider helper
    # -------------------------------------------------
    def _divider(self, column):
        ctk.CTkFrame(
            self,
            width=4,
            fg_color="#1e293b"
        ).grid(
            row=0,
            column=column,
            rowspan=2,
            sticky="ns",
            pady=8
        )

    # -------------------------------------------------
    # Public API
    # -------------------------------------------------
    def reset(self):
        """Reset all dynamic fields (called on symbol change)."""
        self.price.configure(text="--")
        self.change_pct.configure(text="--%", text_color="#64748b")
        self.change_value.configure(text="--", text_color="#64748b")
        self.volume_value.configure(text="--")
        self.hl_value.configure(text="-- / --")

    def update_symbol(self, symbol: str):
        self.symbol.configure(text=symbol)

    def update_price(self, price: float):
        self.price.configure(text=f"{price:,.2f}")

    def update_change(self, pct: float, value: float):
        color = "#22c55e" if pct >= 0 else "#ef4444"
        sign = "+" if pct >= 0 else ""

        self.change_pct.configure(
            text=f"{sign}{pct:.2f}%",
            text_color=color
        )
        self.change_value.configure(
            text=f"{sign}{value:,.0f}",
            text_color=color
        )

    def update_volume(self, volume: float):
        if volume >= 1e9:
            text = f"{volume / 1e9:.2f}B"
        elif volume >= 1e6:
            text = f"{volume / 1e6:.2f}M"
        else:
            text = f"{volume:,.0f}"
        self.volume_value.configure(text=text)

    def update_high_low(self, high: float, low: float):
        self.hl_value.configure(text=f"{high:,.0f} / {low:,.0f}")
    