# data/binance_ws.py
import json
import threading
import websocket
from datetime import datetime


class BinanceCombinedWS:
    def __init__(
        self,
        symbol: str,
        interval: str = "1h",
        on_trade=None,
        on_kline_close=None,
        on_ticker=None,
    ):
        self.symbol = symbol.lower()
        self.interval = interval
        self.on_trade = on_trade
        self.on_kline_close = on_kline_close
        self.on_ticker = on_ticker
        self.ws = None

    def start(self):
        streams = (
            f"{self.symbol}@trade/"
            f"{self.symbol}@kline_{self.interval}/"
            f"{self.symbol}@ticker"
        )
        url = f"wss://stream.binance.com:9443/stream?streams={streams}"

        self.ws = websocket.WebSocketApp(
            url,
            on_message=self._on_message
        )
        threading.Thread(target=self.ws.run_forever, daemon=True).start()

    def stop(self):
        if self.ws:
            self.ws.close()
            self.ws = None

    def _on_message(self, ws, message):
        msg = json.loads(message)
        stream = msg["stream"]
        data = msg["data"]

        # -------- trade (realtime) --------
        if stream.endswith("@trade"):
            ts = datetime.fromtimestamp(data["T"] / 1000)
            price = float(data["p"])
            qty = float(data["q"])
            is_sell = data["m"]

            if self.on_trade:
                self.on_trade(ts, price, qty, is_sell)

        # -------- kline close --------
        elif stream.endswith(f"@kline_{self.interval}"):
            k = data["k"]
            if not k["x"]:
                return

            ts = datetime.fromtimestamp(k["t"] / 1000)
            o = float(k["o"])
            h = float(k["h"])
            l = float(k["l"])
            c = float(k["c"])
            v = float(k["v"])

            if self.on_kline_close:
                self.on_kline_close(ts, o, h, l, c, v)

        # -------- 24h ticker --------
        elif stream.endswith("@ticker"):
            if self.on_ticker:
                self.on_ticker({
                    "last": float(data["c"]),
                    "change": float(data["p"]),
                    "change_pct": float(data["P"]),
                    "high": float(data["h"]),
                    "low": float(data["l"]),
                    "volume": float(data["q"]),
                })
