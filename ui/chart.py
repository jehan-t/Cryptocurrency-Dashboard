# ui/chart.py
import customtkinter as ctk
from matplotlib.backends.backend_tkagg import FigureCanvasTkAgg
from matplotlib.figure import Figure
from matplotlib.patches import Rectangle
import matplotlib.dates as mdates
import time


class PriceChart(ctk.CTkFrame):
    def __init__(self, parent):
        super().__init__(parent, corner_radius=16)
        self.configure(fg_color="#020617")

        # -----------------------------
        # Figure & Axes
        # -----------------------------
        self.fig = Figure(figsize=(6, 4), dpi=100)
        self.fig.patch.set_facecolor("#020617")

        self.ax_price = self.fig.add_subplot(2, 1, 1)
        self.ax_volume = self.fig.add_subplot(2, 1, 2, sharex=self.ax_price)

        self._setup_axes()

        self.canvas = FigureCanvasTkAgg(self.fig, master=self)
        self.canvas.get_tk_widget().pack(fill="both", expand=True, padx=10, pady=10)

        # -----------------------------
        # internal buffers (OHLC)
        # -----------------------------
        self.times = []
        self.opens = []
        self.highs = []
        self.lows = []
        self.closes = []
        self.volumes = []

        # -----------------------------
        # performance control
        # -----------------------------
        self._last_draw = 0.0
        self._draw_interval = 0.2  # seconds (~5 FPS)

    # -------------------------------------------------
    # Public API
    # -------------------------------------------------

    def set_data(self, times, ohlc, volumes):
        self.times = times[-120:]
        self.opens = [o for o, h, l, c in ohlc][-120:]
        self.highs = [h for o, h, l, c in ohlc][-120:]
        self.lows = [l for o, h, l, c in ohlc][-120:]
        self.closes = [c for o, h, l, c in ohlc][-120:]
        self.volumes = volumes[-120:]

        self._force_redraw()

    def update_latest(self, ts, o, h, l, c, v):
        self.times.append(ts)
        self.opens.append(o)
        self.highs.append(h)
        self.lows.append(l)
        self.closes.append(c)
        self.volumes.append(v)

        self._trim()
        self._force_redraw()

    def update_realtime_price(self, price, qty):
        if not self.closes:
            return

        self.closes[-1] = price
        self.highs[-1] = max(self.highs[-1], price)
        self.lows[-1] = min(self.lows[-1], price)
        self.volumes[-1] += qty

        self._maybe_redraw()

    # -------------------------------------------------
    # Internal helpers
    # -------------------------------------------------

    def _trim(self, limit=24):
        self.times = self.times[-limit:]
        self.opens = self.opens[-limit:]
        self.highs = self.highs[-limit:]
        self.lows = self.lows[-limit:]
        self.closes = self.closes[-limit:]
        self.volumes = self.volumes[-limit:]

    def _maybe_redraw(self):
        now = time.time()
        if now - self._last_draw < self._draw_interval:
            return
        self._redraw()
        self._last_draw = now

    def _force_redraw(self):
        self._redraw()
        self._last_draw = time.time()

    def _setup_axes(self):
        for ax in (self.ax_price, self.ax_volume):
            ax.set_facecolor("#020617")
            ax.grid(True, color="#1e293b", linewidth=0.5, alpha=0.4)
            ax.tick_params(colors="#94a3b8")
            for spine in ax.spines.values():
                spine.set_color("#1e293b")

        self.ax_price.tick_params(labelbottom=False)
        self.fig.subplots_adjust(hspace=0.05)

    def _redraw(self):
        if not self.times:
            return

        self.ax_price.cla()
        self.ax_volume.cla()
        self._setup_axes()

        width = 0.02

        for i, t in enumerate(self.times):
            o, h, l, c = self.opens[i], self.highs[i], self.lows[i], self.closes[i]
            color = "#22c55e" if c >= o else "#ef4444"

            self.ax_price.vlines(t, l, h, color=color, linewidth=1)
            self.ax_price.add_patch(
                Rectangle(
                    (mdates.date2num(t) - width / 2, min(o, c)),
                    width,
                    abs(c - o),
                    facecolor=color,
                    edgecolor=color,
                    antialiased=False,
                )
            )

        # EMA
        ema = self._ema(self.closes, 20)
        self.ax_price.plot(
            self.times, ema, color="#facc15", linewidth=1.2, label="EMA 20"
        )

        self.ax_price.legend(
            loc="upper left", fontsize=12, frameon=False, labelcolor="#e5e7eb"
        )

        # volume
        self.ax_volume.bar(
            self.times,
            self.volumes,
            width=width,
            color="#64748b",
            alpha=0.6,
        )
        self.ax_volume.xaxis.set_major_formatter(mdates.DateFormatter("%H:%M"))

        self.canvas.draw_idle()

    def _ema(self, data, span):
        alpha = 2 / (span + 1)
        ema = [data[0]]
        for p in data[1:]:
            ema.append(alpha * p + (1 - alpha) * ema[-1])
        return ema
