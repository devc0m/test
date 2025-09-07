import tkinter as tk
from tkinter import ttk, messagebox
import math
from typing import Optional

class CaptchaCalculator:
    def __init__(self):
        self.root = tk.Tk()
        self.setup_window()
        self.setup_styles()
        self.setup_variables()
        self.create_widgets()
        self.setup_bindings()
        
    def setup_window(self):
        """Configure the main window"""
        self.root.title("💰 Калькулятор Стоимости Капчи Pro")
        self.root.geometry("500x600")
        self.root.configure(bg="#f8fafc")
        self.root.resizable(True, True)
        self.root.minsize(450, 550)
        
        # Center the window
        self.root.update_idletasks()
        x = (self.root.winfo_screenwidth() // 2) - (500 // 2)
        y = (self.root.winfo_screenheight() // 2) - (600 // 2)
        self.root.geometry(f"500x600+{x}+{y}")
        
    def setup_styles(self):
        """Configure modern styles"""
        self.style = ttk.Style()
        self.style.theme_use("clam")
        
        # Custom styles
        self.style.configure("Title.TLabel", 
                           font=("Segoe UI", 18, "bold"), 
                           background="#f8fafc", 
                           foreground="#1e293b")
        
        self.style.configure("Subtitle.TLabel", 
                           font=("Segoe UI", 10), 
                           background="#f8fafc", 
                           foreground="#64748b")
        
        self.style.configure("Card.TFrame", 
                           background="#ffffff", 
                           relief="solid", 
                           borderwidth=1)
        
        self.style.configure("Input.TEntry", 
                           font=("Segoe UI", 12), 
                           padding=(12, 8), 
                           relief="flat",
                           borderwidth=2,
                           focuscolor="#3b82f6")
        
        self.style.configure("Result.TLabel", 
                           font=("Segoe UI", 28, "bold"), 
                           foreground="#059669")
        
        self.style.configure("Info.TLabel", 
                           font=("Segoe UI", 9), 
                           foreground="#6b7280")
        
        self.style.configure("Modern.TButton", 
                           font=("Segoe UI", 10, "bold"), 
                           padding=(12, 8))
        
        # Configure button colors
        self.style.map("Modern.TButton",
                      background=[("active", "#3b82f6"), ("pressed", "#2563eb")],
                      foreground=[("active", "white"), ("pressed", "white")])
        
    def setup_variables(self):
        """Setup tkinter variables"""
        self.cost_var = tk.StringVar(value="0.50")
        self.rows_var = tk.StringVar(value="1000")
        self.total_var = tk.StringVar(value="$0.50")
        self.animation_step = 0
        
    def create_widgets(self):
        """Create and layout all widgets"""
        # Main container
        main_frame = ttk.Frame(self.root, padding="20")
        main_frame.pack(fill=tk.BOTH, expand=True)
        
        # Header
        self.create_header(main_frame)
        
        # Input card
        self.create_input_card(main_frame)
        
        # Result card
        self.create_result_card(main_frame)
        
        # Features card
        self.create_features_card(main_frame)
        
        # Footer
        self.create_footer(main_frame)
        
    def create_header(self, parent):
        """Create header section"""
        header_frame = ttk.Frame(parent)
        header_frame.pack(fill=tk.X, pady=(0, 20))
        
        title = ttk.Label(header_frame, text="💰 Калькулятор Стоимости Капчи", style="Title.TLabel")
        title.pack()
        
        subtitle = ttk.Label(header_frame, text="Профессиональный инструмент для расчета затрат на решение капчи", style="Subtitle.TLabel")
        subtitle.pack(pady=(5, 0))
        
    def create_input_card(self, parent):
        """Create input section"""
        card = ttk.Frame(parent, style="Card.TFrame", padding="20")
        card.pack(fill=tk.X, pady=(0, 15))
        
        # Cost per 1k input
        cost_frame = ttk.Frame(card)
        cost_frame.pack(fill=tk.X, pady=(0, 15))
        
        ttk.Label(cost_frame, text="Стоимость за 1,000 капч ($)", font=("Segoe UI", 11, "bold")).pack(anchor="w")
        self.cost_entry = ttk.Entry(cost_frame, textvariable=self.cost_var, style="Input.TEntry", width=20)
        self.cost_entry.pack(fill=tk.X, pady=(5, 0))
        
        # Preset buttons for cost
        preset_frame = ttk.Frame(cost_frame)
        preset_frame.pack(fill=tk.X, pady=(5, 0))
        
        presets = [("$0.50", "0.50"), ("$1.00", "1.00"), ("$2.00", "2.00"), ("$5.00", "5.00")]
        for text, value in presets:
            btn = ttk.Button(preset_frame, text=text, style="Modern.TButton", 
                           command=lambda v=value: self.set_cost(v))
            btn.pack(side=tk.LEFT, padx=(0, 5))
        
        # Number of rows input
        rows_frame = ttk.Frame(card)
        rows_frame.pack(fill=tk.X, pady=(0, 10))
        
        ttk.Label(rows_frame, text="Количество капч", font=("Segoe UI", 11, "bold")).pack(anchor="w")
        self.rows_entry = ttk.Entry(rows_frame, textvariable=self.rows_var, style="Input.TEntry", width=20)
        self.rows_entry.pack(fill=tk.X, pady=(5, 0))
        
        # Preset buttons for rows
        rows_preset_frame = ttk.Frame(rows_frame)
        rows_preset_frame.pack(fill=tk.X, pady=(5, 0))
        
        row_presets = [("1K", "1000"), ("10K", "10000"), ("100K", "100000"), ("1M", "1000000")]
        for text, value in row_presets:
            btn = ttk.Button(rows_preset_frame, text=text, style="Modern.TButton", 
                           command=lambda v=value: self.set_rows(v))
            btn.pack(side=tk.LEFT, padx=(0, 5))
        
    def create_result_card(self, parent):
        """Create result display section"""
        card = ttk.Frame(parent, style="Card.TFrame", padding="25")
        card.pack(fill=tk.X, pady=(0, 15))
        
        # Main result
        result_frame = ttk.Frame(card)
        result_frame.pack(expand=True)
        
        ttk.Label(result_frame, text="Общая стоимость:", font=("Segoe UI", 12)).pack()
        self.result_label = ttk.Label(result_frame, textvariable=self.total_var, style="Result.TLabel")
        self.result_label.pack(pady=(10, 0))
        
        # Cost breakdown
        self.breakdown_label = ttk.Label(result_frame, text="", style="Info.TLabel")
        self.breakdown_label.pack(pady=(10, 0))
        
        # Progress bar for visual appeal
        self.progress = ttk.Progressbar(card, mode="indeterminate", length=300)
        self.progress.pack(pady=(15, 0))
        self.progress.start(15)
        
    def create_features_card(self, parent):
        """Create additional features section"""
        card = ttk.Frame(parent, style="Card.TFrame", padding="20")
        card.pack(fill=tk.X, pady=(0, 15))
        
        ttk.Label(card, text="Дополнительные функции", font=("Segoe UI", 12, "bold")).pack(anchor="w")
        
        # Feature buttons
        features_frame = ttk.Frame(card)
        features_frame.pack(fill=tk.X, pady=(10, 0))
        
        ttk.Button(features_frame, text="📊 График затрат", style="Modern.TButton", 
                  command=self.show_cost_chart).pack(side=tk.LEFT, padx=(0, 10))
        
        ttk.Button(features_frame, text="💾 Сохранить расчет", style="Modern.TButton", 
                  command=self.save_calculation).pack(side=tk.LEFT, padx=(0, 10))
        
        ttk.Button(features_frame, text="ℹ️ Справка", style="Modern.TButton", 
                  command=self.show_help).pack(side=tk.LEFT)
        
    def create_footer(self, parent):
        """Create footer section"""
        footer_frame = ttk.Frame(parent)
        footer_frame.pack(fill=tk.X, pady=(10, 0))
        
        ttk.Label(footer_frame, text="💡 Совет: Используйте кнопки быстрого выбора для удобства", 
                 style="Info.TLabel").pack()
        
    def setup_bindings(self):
        """Setup event bindings"""
        self.cost_entry.bind("<KeyRelease>", self.on_input_change)
        self.rows_entry.bind("<KeyRelease>", self.on_input_change)
        self.cost_entry.bind("<FocusOut>", self.validate_input)
        self.rows_entry.bind("<FocusOut>", self.validate_input)
        
        # Initial calculation
        self.calculate_cost()
        
    def set_cost(self, value: str):
        """Set cost value from preset button"""
        self.cost_var.set(value)
        self.calculate_cost()
        
    def set_rows(self, value: str):
        """Set rows value from preset button"""
        self.rows_var.set(value)
        self.calculate_cost()
        
    def on_input_change(self, event=None):
        """Handle input changes with debouncing"""
        self.root.after(300, self.calculate_cost)  # Debounce calculation
        
    def validate_input(self, event=None):
        """Validate and format input values"""
        try:
            cost = float(self.cost_var.get() or 0)
            rows = float(self.rows_var.get() or 0)
            
            if cost < 0:
                self.cost_var.set("0.00")
            if rows < 0:
                self.rows_var.set("0")
                
        except ValueError:
            pass
            
    def calculate_cost(self):
        """Calculate and display the total cost"""
        try:
            cost_per_1k = float(self.cost_var.get() or 0)
            num_rows = float(self.rows_var.get() or 0)
            
            if cost_per_1k < 0 or num_rows < 0:
                raise ValueError("Negative values not allowed")
                
            total_cost = (num_rows / 1000) * cost_per_1k
            
            # Format the result
            if total_cost >= 1000000:
                formatted_cost = f"${total_cost/1000000:.2f}M"
            elif total_cost >= 1000:
                formatted_cost = f"${total_cost/1000:.2f}K"
            else:
                formatted_cost = f"${total_cost:.2f}"
                
            self.total_var.set(formatted_cost)
            
            # Update breakdown
            self.update_breakdown(cost_per_1k, num_rows, total_cost)
            
            # Animate result
            self.animate_result()
            
        except ValueError as e:
            self.total_var.set("$0.00")
            self.breakdown_label.config(text="")
            
    def update_breakdown(self, cost_per_1k: float, num_rows: float, total_cost: float):
        """Update cost breakdown information"""
        breakdown_text = f"${cost_per_1k:.2f} × {num_rows:,.0f} капч ÷ 1,000 = ${total_cost:.2f}"
        self.breakdown_label.config(text=breakdown_text)
        
    def animate_result(self):
        """Animate the result with color changes"""
        colors = ["#059669", "#10b981", "#34d399", "#6ee7b7", "#34d399", "#10b981"]
        
        def animate(step=0):
            if step < len(colors) * 2:
                color = colors[step % len(colors)]
                self.style.configure("Result.TLabel", foreground=color)
                self.root.after(100, lambda: animate(step + 1))
            else:
                self.style.configure("Result.TLabel", foreground="#059669")
                
        animate()
        
    def show_cost_chart(self):
        """Show a simple cost chart window"""
        chart_window = tk.Toplevel(self.root)
        chart_window.title("📊 График затрат")
        chart_window.geometry("400x300")
        chart_window.configure(bg="#f8fafc")
        
        # Simple text-based chart
        chart_frame = ttk.Frame(chart_window, padding="20")
        chart_frame.pack(fill=tk.BOTH, expand=True)
        
        ttk.Label(chart_frame, text="Стоимость по объемам:", font=("Segoe UI", 12, "bold")).pack()
        
        try:
            cost_per_1k = float(self.cost_var.get() or 0)
            volumes = [1000, 5000, 10000, 50000, 100000, 500000, 1000000]
            
            for volume in volumes:
                cost = (volume / 1000) * cost_per_1k
                text = f"{volume:,} капч = ${cost:,.2f}"
                ttk.Label(chart_frame, text=text, font=("Segoe UI", 10)).pack(anchor="w", pady=2)
                
        except ValueError:
            ttk.Label(chart_frame, text="Введите корректные значения", 
                     foreground="red").pack()
            
    def save_calculation(self):
        """Save current calculation to a file"""
        try:
            cost_per_1k = float(self.cost_var.get() or 0)
            num_rows = float(self.rows_var.get() or 0)
            total_cost = (num_rows / 1000) * cost_per_1k
            
            with open("captcha_calculation.txt", "w", encoding="utf-8") as f:
                f.write("=== РАСЧЕТ СТОИМОСТИ КАПЧИ ===\n\n")
                f.write(f"Стоимость за 1,000 капч: ${cost_per_1k:.2f}\n")
                f.write(f"Количество капч: {num_rows:,.0f}\n")
                f.write(f"Общая стоимость: ${total_cost:.2f}\n")
                f.write(f"Стоимость за капчу: ${cost_per_1k/1000:.4f}\n")
                
            messagebox.showinfo("Сохранено", "Расчет сохранен в файл 'captcha_calculation.txt'")
            
        except ValueError:
            messagebox.showerror("Ошибка", "Введите корректные значения для сохранения")
            
    def show_help(self):
        """Show help information"""
        help_text = """
💰 КАЛЬКУЛЯТОР СТОИМОСТИ КАПЧИ - СПРАВКА

📋 Как использовать:
1. Введите стоимость за 1,000 капч в долларах
2. Укажите количество капч для решения
3. Результат рассчитывается автоматически

⚡ Быстрый выбор:
• Используйте кнопки с предустановленными значениями
• Кнопки стоимости: $0.50, $1.00, $2.00, $5.00
• Кнопки объема: 1K, 10K, 100K, 1M

📊 Дополнительные функции:
• График затрат - показывает стоимость для разных объемов
• Сохранить расчет - экспорт в текстовый файл
• Автоматическая валидация ввода

💡 Советы:
• Все расчеты в реальном времени
• Поддержка больших чисел (миллионы)
• Форматирование результатов (K, M)
        """
        
        messagebox.showinfo("Справка", help_text)
        
    def run(self):
        """Start the application"""
        self.root.mainloop()

if __name__ == "__main__":
    app = CaptchaCalculator()
    app.run()