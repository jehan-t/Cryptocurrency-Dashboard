# ui/dashboard.py
import customtkinter as ctk

from ui.header import Header
from ui.widgets.top_widget import TopWidget
from ui.chart import PriceChart
from ui.widgets.recent_trade import RecentTradeWidget
from controller.market_controller import MarketController
from ui.loading_overlay import LoadingOverlay


class Dashboard(ctk.CTk):
    def __init__(self):
        super().__init__()

        # ------------------------------
        # Window
        # ------------------------------
        self.title("Crypto Dashboard")
        self.geometry("1200x800")
        self.minsize(1000, 700)
        self.configure(fg_color="#0f172a")

        # ------------------------------
        # Grid layout (3 rows x 2 cols)
        # ------------------------------
        self.grid_columnconfigure(0, weight=3)
        self.grid_columnconfigure(1, weight=1)

        self.grid_rowconfigure(0, weight=0)  # header
        self.grid_rowconfigure(1, weight=0)  # market section
        self.grid_rowconfigure(2, weight=1)  # main content

        # assets
        self.assets = ["BTCUSDT", "ETHUSDT", "BNBUSDT", "SOLUSDT", "XRPUSDT"]
        self.active_symbol = self.assets[0]

        # ------------------------------
        # Build UI
        # ------------------------------
        self._build_header()
        self._build_market_section()
        self._build_chart()
        self._build_recent_trade()
        self.loading = LoadingOverlay(self)

        # ------------------------------
        # Controller (AFTER UI READY)
        # ------------------------------
        self.controller = MarketController(
            chart=self.chart,
            top_widget=self.top_widget,
            recent_trade_widget=self.recent_trade,
            loading_overlay=self.loading,
        )

        self.controller.start(self.active_symbol)

    # --------------------------------------------------
    # UI Sections
    # --------------------------------------------------

    def _build_header(self):
        self.header = Header(self)
        self.header.set_symbol(self.active_symbol)
        self.header.grid(
            row=0,
            column=0,
            columnspan=2,
            sticky="nsew",
            padx=20,
            pady=(16, 6),
        )

    def _build_market_section(self):
        # ==============================
        # Market container
        # ==============================
        container = ctk.CTkFrame(
            self,
            corner_radius=18,
            fg_color="#020617",
            border_width=1,
            border_color="#1e293b",
        )
        container.grid(
            row=1,
            column=0,
            columnspan=2,
            sticky="nsew",
            padx=20,
            pady=(0, 10),
        )
        container.grid_columnconfigure(0, weight=1)

        # ==============================
        # Section label
        # ==============================
        section_label = ctk.CTkLabel(
            container,
            text="ASSET SELECTION & MARKET SNAPSHOT",
            font=ctk.CTkFont(size=11, weight="bold"),
            text_color="#64748b",
        )
        section_label.grid(
            row=0,
            column=0,
            sticky="w",
            padx=16,
            pady=(8, 2),
        )

        # ==============================
        # Asset Tabs
        # ==============================
        self.tabview = ctk.CTkTabview(
            container,
            height=34,
            corner_radius=10,
            fg_color="transparent",
            segmented_button_fg_color="#020617",
            segmented_button_selected_color="#1e293b",
            segmented_button_selected_hover_color="#334155",
            segmented_button_unselected_color="#020617",
            segmented_button_unselected_hover_color="#111827",
            text_color="#e5e7eb",
            text_color_disabled="#64748b",
        )
        self.tabview.grid(
            row=1,
            column=0,
            sticky="ew",
            padx=16,
            pady=(4, 0),
        )

        for symbol in self.assets:
            self.tabview.add(symbol)

        self.tabview.set(self.active_symbol)
        self.tabview.configure(command=self._on_tab_change)

        # font ของ tab
        self.tabview._segmented_button.configure(
            font=ctk.CTkFont(size=14, weight="bold")
        )

        # ==============================
        # Divider
        # ==============================
        ctk.CTkFrame(
            container,
            height=4,
            fg_color="#1e293b",
        ).grid(
            row=2,
            column=0,
            sticky="ew",
            padx=12,
            pady=(6, 8),
        )

        # ==============================
        # Top Widget
        # ==============================
        self.top_widget = TopWidget(container)
        self.top_widget.grid(
            row=3,
            column=0,
            sticky="nsew",
            padx=12,
            pady=(0, 10),
        )

    def _build_chart(self):
        self.chart = PriceChart(self)
        self.chart.grid(
            row=2,
            column=0,
            sticky="nsew",
            padx=(20, 10),
            pady=(8, 16),
        )

    def _build_recent_trade(self):
        self.recent_trade = RecentTradeWidget(self, limit=15)
        self.recent_trade.grid(
            row=2,
            column=1,
            sticky="nsew",
            padx=(10, 20),
            pady=(8, 16),
        )

    # --------------------------------------------------
    # Events
    # --------------------------------------------------

    def _on_tab_change(self):
        symbol = self.tabview.get()
        self.active_symbol = symbol

        # update header
        self.header.set_symbol(symbol)

        # notify controller
        self.controller.change_symbol(symbol)
