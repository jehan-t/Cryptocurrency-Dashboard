from data.binance_ws import BinanceCombinedWS
from data.binance_rest import get_klines
import threading
import time
from collections import deque


class MarketController:
    def __init__(self, chart, top_widget, recent_trade_widget, loading_overlay):
        self.chart = chart
        self.top_widget = top_widget
        self.recent_trade_widget = recent_trade_widget
        self.loading = loading_overlay

        self.ws = None
        self.symbol = None

        # -------------------------
        # recent trades state
        # -------------------------
        self._recent_trades = deque(maxlen=15)
        self._trade_timer_running = False

        # -------------------------
        # throttle control
        # -------------------------
        self._last_price_push = 0.0
        self._price_interval = 0.15  # ~6 FPS

    # -------------------------------------------------
    # Public API
    # -------------------------------------------------
    def start(self, symbol):
        self.change_symbol(symbol)

    def change_symbol(self, symbol):
        self.symbol = symbol

        # -------------------------
        # show loading overlay
        # -------------------------
        self.loading.after(
            0,
            self.loading.show,
            f"Loading {symbol} data..."
        )

        # -------------------------
        # stop old websocket
        # -------------------------
        if self.ws:
            self.ws.stop()
            self.ws = None

        # -------------------------
        # RESET UI
        # -------------------------
        self.top_widget.after(0, self.top_widget.reset)
        self.top_widget.after(0, self.top_widget.update_symbol, symbol)
        self._recent_trades.clear()

        # -------------------------
        # load history (REST)
        # -------------------------
        threading.Thread(
            target=self._load_history,
            daemon=True
        ).start()

        # -------------------------
        # start websocket
        # -------------------------
        self.ws = BinanceCombinedWS(
            symbol=symbol,
            interval="1h",
            on_trade=self._on_trade,
            on_kline_close=self._on_kline_close,
            on_ticker=self._on_ticker,
        )
        self.ws.start()

        # -------------------------
        # start recent trade renderer
        # -------------------------
        if not self._trade_timer_running:
            self._start_trade_timer()

    # -------------------------------------------------
    # REST
    # -------------------------------------------------
    def _load_history(self):
        times, ohlc, volumes = get_klines(self.symbol)

        self.chart.after(
            0,
            self.chart.set_data,
            times,
            ohlc,
            volumes
        )

        self.loading.after(0, self.loading.hide)

    # -------------------------------------------------
    # WebSocket callbacks
    # -------------------------------------------------

    def _on_trade(self, ts, price, qty, is_sell):
        now = time.time()

        # 🔥 throttle realtime price push
        if now - self._last_price_push >= self._price_interval:
            self._last_price_push = now

            self.top_widget.after(
                0, self.top_widget.update_price, price
            )

            self.chart.after(
                0, self.chart.update_realtime_price, price, qty
            )

        # recent trade (no throttle)
        side = "SELL" if is_sell else "BUY"
        self._recent_trades.appendleft({
            "time": ts.strftime("%H:%M:%S"),
            "price": price,
            "qty": qty,
            "side": side,
        })

    def _on_kline_close(self, ts, o, h, l, c, v):
        self.chart.after(
            0,
            self.chart.update_latest,
            ts, o, h, l, c, v
        )

    def _on_ticker(self, data):
        # snapshot hero (24h)
        self.top_widget.after(
            0,
            self.top_widget.update_change,
            data["change_pct"],
            data["change"]
        )
        self.top_widget.after(
            0,
            self.top_widget.update_volume,
            data["volume"]
        )
        self.top_widget.after(
            0,
            self.top_widget.update_high_low,
            data["high"],
            data["low"]
        )

    # -------------------------------------------------
    # Recent trade renderer
    # -------------------------------------------------
    def _start_trade_timer(self):
        self._trade_timer_running = True

        def tick():
            if not self.recent_trade_widget.winfo_exists():
                return

            self.recent_trade_widget.update_trades(
                list(self._recent_trades)
            )
            self.recent_trade_widget.after(200, tick)

        tick()
