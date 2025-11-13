# File: stock_trade_dashboard.py
import tkinter as tk
from tkinter import messagebox
import random

class Stock:
    def __init__(self, symbol, current_price, previous_price):
        self.symbol = symbol
        self.current_price = current_price
        self.previous_price = previous_price

    def get_trend(self):
        if self.current_price > self.previous_price:
            return "📈 Upward"
        elif self.current_price < self.previous_price:
            return "📉 Downward"
        else:
            return "⚖️ Stable"

class TradeAgent:
    def decide_action(self, stock):
        if stock.current_price > stock.previous_price * 1.05:
            return "💰 SELL"
        elif stock.current_price < stock.previous_price * 0.95:
            return "🛒 BUY"
        else:
            return "🤔 HOLD"

class StockTradeDashboard:
    def __init__(self, root):
        self.root = root
        self.root.title("📊 Stock Trade Decision Agent Dashboard")
        self.root.geometry("600x450")
        self.root.config(bg="#F5FAFF")

        self.agent = TradeAgent()

        title = tk.Label(root, text="🤖 Stock Trade Decision Agent", 
                         font=("Arial", 20, "bold"), bg="#F5FAFF")
        title.pack(pady=15)

        form_frame = tk.Frame(root, bg="#F5FAFF")
        form_frame.pack(pady=10)

        tk.Label(form_frame, text="Stock Symbol:", bg="#F5FAFF", font=("Arial", 12)).grid(row=0, column=0, sticky="e", padx=10, pady=5)
        self.symbol_entry = tk.Entry(form_frame, font=("Arial", 12))
        self.symbol_entry.grid(row=0, column=1, padx=10)

        tk.Label(form_frame, text="Current Price:", bg="#F5FAFF", font=("Arial", 12)).grid(row=1, column=0, sticky="e", padx=10, pady=5)
        self.current_entry = tk.Entry(form_frame, font=("Arial", 12))
        self.current_entry.grid(row=1, column=1, padx=10)

        tk.Label(form_frame, text="Previous Price:", bg="#F5FAFF", font=("Arial", 12)).grid(row=2, column=0, sticky="e", padx=10, pady=5)
        self.previous_entry = tk.Entry(form_frame, font=("Arial", 12))
        self.previous_entry.grid(row=2, column=1, padx=10)

        btn_frame = tk.Frame(root, bg="#F5FAFF")
        btn_frame.pack(pady=15)

        tk.Button(btn_frame, text="🔍 Analyze", font=("Arial", 12, "bold"), bg="#B3E5FC",
                  command=self.analyze).grid(row=0, column=0, padx=10)
        tk.Button(btn_frame, text="🎲 Random Data", font=("Arial", 12, "bold"), bg="#FFF59D",
                  command=self.random_data).grid(row=0, column=1, padx=10)
        tk.Button(btn_frame, text="🧹 Clear", font=("Arial", 12, "bold"), bg="#FFCCBC",
                  command=self.clear_fields).grid(row=0, column=2, padx=10)

        self.trend_label = tk.Label(root, text="Market Trend: --", font=("Arial", 14), bg="#F5FAFF")
        self.trend_label.pack(pady=10)

        self.decision_label = tk.Label(root, text="Agent Decision: --", font=("Arial", 16, "bold"), bg="#F5FAFF")
        self.decision_label.pack(pady=10)

    def analyze(self):
        symbol = self.symbol_entry.get()
        try:
            current = float(self.current_entry.get())
            previous = float(self.previous_entry.get())
        except ValueError:
            messagebox.showerror("Error", "Please enter valid numeric values!")
            return

        stock = Stock(symbol, current, previous)
        trend = stock.get_trend()
        decision = self.agent.decide_action(stock)

        self.trend_label.config(text=f"Market Trend: {trend}")
        self.decision_label.config(text=f"Agent Decision: {decision}")

        messagebox.showinfo("Analysis Result",
                            f"Stock: {symbol}\nTrend: {trend}\nDecision: {decision}")

    def random_data(self):
        self.symbol_entry.delete(0, tk.END)
        self.symbol_entry.insert(0, random.choice(["AAPL", "TSLA", "GOOG", "INFY", "RELIANCE"]))

        prev_price = random.uniform(100, 1000)
        curr_price = prev_price * random.uniform(0.9, 1.1)

        self.previous_entry.delete(0, tk.END)
        self.previous_entry.insert(0, f"{prev_price:.2f}")
        self.current_entry.delete(0, tk.END)
        self.current_entry.insert(0, f"{curr_price:.2f}")

    def clear_fields(self):
        self.symbol_entry.delete(0, tk.END)
        self.current_entry.delete(0, tk.END)
        self.previous_entry.delete(0, tk.END)
        self.trend_label.config(text="Market Trend: --")
        self.decision_label.config(text="Agent Decision: --")

# Run GUI
if __name__ == "__main__":
    root = tk.Tk()
    app = StockTradeDashboard(root)
    root.mainloop()