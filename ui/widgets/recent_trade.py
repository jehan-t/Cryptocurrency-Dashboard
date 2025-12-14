# ui/widgets/recent_trade_widget.py
import customtkinter as ctk


class RecentTradeWidget(ctk.CTkFrame):
    def __init__(self, parent, limit=15):
        super().__init__(parent, corner_radius=16)
        self.configure(fg_color="#020617")

        self.limit = limit
        self.rows = []
        self.grid_propagate(False)
        self.configure(width=200)

        # title
        title = ctk.CTkLabel(
            self,
            text="RECENT TRADES",
            font=ctk.CTkFont(size=12, weight="bold"),
            text_color="#94a3b8",
        )
        title.grid(row=0, column=0, columnspan=4, sticky="w", padx=12, pady=(10, 6))

        # headers
        headers = ["TIME", "PRICE", "AMOUNT", "SIDE"]
        for i, h in enumerate(headers):
            ctk.CTkLabel(
                self,
                text=h,
                font=ctk.CTkFont(size=11),
                text_color="#d4d6d9",
            ).grid(row=1, column=i, sticky="w", padx=12)

        # rows (pre-create)
        for i in range(limit):
            row = self._create_row(i + 2)
            self.rows.append(row)

    def _create_row(self, row):
        time = ctk.CTkLabel(self, text="--", font=ctk.CTkFont(size=12))
        price = ctk.CTkLabel(self, text="--", font=ctk.CTkFont(size=12, weight="bold"))
        qty = ctk.CTkLabel(self, text="--", font=ctk.CTkFont(size=12))
        side = ctk.CTkLabel(self, text="--", font=ctk.CTkFont(size=12))

        time.grid(row=row, column=0, sticky="w", padx=12)
        price.grid(row=row, column=1, sticky="w", padx=12)
        qty.grid(row=row, column=2, sticky="w", padx=12)
        side.grid(row=row, column=3, sticky="w", padx=12)

        return {
            "time": time,
            "price": price,
            "qty": qty,
            "side": side,
        }

    # -------------------------------------------------
    # Public API
    # -------------------------------------------------
    def update_trades(self, trades: list[dict]):
        """
        trades = [
            {
                time, price, qty, side
            }
        ]
        """
        for i in range(self.limit):
            if i < len(trades):
                t = trades[i]
                color = "#22c55e" if t["side"] == "BUY" else "#ef4444"

                self.rows[i]["time"].configure(text=t["time"], text_color="#e5e7eb")
                self.rows[i]["price"].configure(
                    text=f"{t['price']:,.2f}",
                    text_color=color,
                )
                self.rows[i]["qty"].configure(text=f"{t['qty']:.4f}", text_color="#e5e7eb")
                self.rows[i]["side"].configure(text=t["side"], text_color=color)
            else:
                # empty row
                self.rows[i]["time"].configure(text="--")
                self.rows[i]["price"].configure(text="--", text_color="#e5e7eb")
                self.rows[i]["qty"].configure(text="--")
                self.rows[i]["side"].configure(text="--")
