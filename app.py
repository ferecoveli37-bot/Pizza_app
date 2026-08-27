# import tkinter as tk
# from tkinter import ttk, messagebox

# from PIL import ImageTk

# import theme
# from data import PIZZAS
# from image_loader import load_pizza_image


# class PizzaOrderApp:
#     def __init__(self, root):
#         self.root = root
#         self.root.title("🍕 Pizza Sifarişi")
#         self.root.configure(bg=theme.BG_MAIN)
#         self.root.resizable(False, False)

#         self.photo_images = {}
#         self.card_photo_images = {}
#         self.card_frames = {}
#         self.selected_name = tk.StringVar()

#         self._load_images()
#         self._build_style()
#         self._build_layout()

#         first_name = next(iter(PIZZAS))
#         self._select_pizza(first_name)


#     def _load_images(self):
#         for name, data in PIZZAS.items():
#             big = load_pizza_image(name, data["image"], theme.IMAGE_DISPLAY_SIZE)
#             self.photo_images[name] = ImageTk.PhotoImage(big)

#             small = load_pizza_image(name, data["image"], theme.CARD_THUMB_SIZE)
#             self.card_photo_images[name] = ImageTk.PhotoImage(small)


#     def _build_style(self):
#         style = ttk.Style()
#         try:
#             style.theme_use("clam")
#         except tk.TclError:
#             pass

#         style.configure("TFrame", background=theme.BG_MAIN)
#         style.configure("Panel.TFrame", background=theme.BG_PANEL)

#         style.configure("TLabel", background=theme.BG_MAIN,
#                          foreground=theme.TEXT_MAIN, font=theme.FONT_BODY)
#         style.configure("Panel.TLabel", background=theme.BG_PANEL,
#                          foreground=theme.TEXT_MAIN, font=theme.FONT_BODY)
#         style.configure("Title.TLabel", background=theme.BG_MAIN,
#                          foreground=theme.ACCENT, font=theme.FONT_TITLE)
#         style.configure("Heading.TLabel", background=theme.BG_PANEL,
#                          foreground=theme.TEXT_MUTED, font=theme.FONT_HEADING)
#         style.configure("Price.TLabel", background=theme.BG_PANEL,
#                          foreground=theme.TEXT_PRICE, font=theme.FONT_PRICE)
#         style.configure("Total.TLabel", background=theme.BG_MAIN,
#                          foreground=theme.TOTAL_COLOR, font=theme.FONT_TOTAL)

#         style.configure("TCombobox", font=theme.FONT_BODY)

#         style.configure("Accent.TButton", font=theme.FONT_BUTTON, padding=10,
#                          background=theme.ACCENT, foreground="#1b1b2a")
#         style.map("Accent.TButton",
#                   background=[("active", "#ffb84d")])


#     def _build_layout(self):
#         outer = tk.Frame(self.root, bg=theme.BG_MAIN, padx=24, pady=20)
#         outer.grid(row=0, column=0)

#         title = ttk.Label(outer, text="Pizza Sifarişi", style="Title.TLabel")
#         title.grid(row=0, column=0, columnspan=2, pady=(0, 18), sticky="w")

#         sidebar = tk.Frame(outer, bg=theme.BG_MAIN)
#         sidebar.grid(row=1, column=0, sticky="n", padx=(0, 20))

#         for name in PIZZAS:
#             self._build_card(sidebar, name)


#         main_panel = tk.Frame(outer, bg=theme.BG_PANEL, padx=20, pady=20)
#         main_panel.grid(row=1, column=1, sticky="n")

#         self.image_label = tk.Label(main_panel, bg=theme.BG_PANEL)
#         self.image_label.grid(row=0, column=0, columnspan=2, pady=(0, 16))

#         ttk.Label(main_panel, text="Pizza növü:", style="Heading.TLabel").grid(
#             row=1, column=0, sticky="w", pady=(0, 4)
#         )
#         self.pizza_combo = ttk.Combobox(
#             main_panel, values=list(PIZZAS.keys()), state="readonly", width=20
#         )
#         self.pizza_combo.grid(row=2, column=0, columnspan=2, sticky="we", pady=(0, 14))
#         self.pizza_combo.bind("<<ComboboxSelected>>", self._on_combo_change)

#         self.price_label = ttk.Label(main_panel, text="Qiymət: -", style="Price.TLabel")
#         self.price_label.grid(row=3, column=0, columnspan=2, sticky="w", pady=(0, 14))

#         ttk.Label(main_panel, text="Say:", style="Heading.TLabel").grid(
#             row=4, column=0, sticky="w", pady=(0, 4)
#         )
#         self.quantity_var = tk.IntVar(value=1)
#         self.quantity_spin = tk.Spinbox(
#             main_panel, from_=1, to=20, textvariable=self.quantity_var,
#             width=18, font=theme.FONT_BODY, justify="center",
#             bg=theme.BG_CARD, fg=theme.TEXT_MAIN, buttonbackground=theme.BG_CARD,
#             relief="flat", highlightthickness=1, highlightbackground=theme.ACCENT,
#             state="readonly", readonlybackground=theme.BG_CARD
#         )
#         self.quantity_spin.grid(row=5, column=0, columnspan=2, sticky="we", pady=(0, 18))

#         pay_button = ttk.Button(
#             main_panel, text="Ödə", style="Accent.TButton", command=self._calculate_total
#         )
#         pay_button.grid(row=6, column=0, columnspan=2, sticky="we")

#         self.total_label = ttk.Label(
#             outer, text="Ümumi məbləğ: 0.00 AZN", style="Total.TLabel"
#         )
#         self.total_label.grid(row=2, column=0, columnspan=2, pady=(18, 0), sticky="w")

#     def _build_card(self, parent, name):
#         data = PIZZAS[name]

#         card = tk.Frame(parent, bg=theme.BG_CARD, padx=10, pady=8, cursor="hand2")
#         card.pack(fill="x", pady=6)

#         thumb = tk.Label(card, image=self.card_photo_images[name], bg=theme.BG_CARD)
#         thumb.grid(row=0, column=0, rowspan=2, padx=(0, 10))

#         name_lbl = tk.Label(
#             card, text=name, bg=theme.BG_CARD, fg=theme.TEXT_MAIN,
#             font=theme.FONT_HEADING, anchor="w",
#         )
#         name_lbl.grid(row=0, column=1, sticky="w")

#         price_lbl = tk.Label(
#             card, text=f"{data['price']:.2f} AZN", bg=theme.BG_CARD,
#             fg=theme.TEXT_PRICE, font=theme.FONT_BODY, anchor="w",
#         )
#         price_lbl.grid(row=1, column=1, sticky="w")

#         for widget in (card, thumb, name_lbl, price_lbl):
#             widget.bind("<Button-1>", lambda e, n=name: self._select_pizza(n))

#         self.card_frames[name] = card


#     def _on_combo_change(self, event=None):
#         name = self.pizza_combo.get()
#         if name:
#             self._select_pizza(name)

#     def _select_pizza(self, name):
#         self.selected_name.set(name)
#         data = PIZZAS[name]

#         self.image_label.configure(image=self.photo_images[name])
#         self.price_label.configure(text=f"Qiymət: {data['price']:.2f} AZN / ədəd")
#         self.pizza_combo.set(name)

#         for pizza_name, card in self.card_frames.items():
#             card.configure(bg=theme.BG_CARD_SELECTED if pizza_name == name else theme.BG_CARD)
#             for child in card.winfo_children():
#                 child.configure(bg=theme.BG_CARD_SELECTED if pizza_name == name else theme.BG_CARD)

#         self.total_label.configure(text="Ümumi məbləğ: 0.00 AZN")

#     def _calculate_total(self):
#         name = self.selected_name.get()
#         if not name:
#             messagebox.showwarning("Xəbərdarlıq", "Zəhmət olmasa pizza növünü seçin.")
#             return

#         try:
#             quantity = int(self.quantity_spin.get())
#         except ValueError:
#             messagebox.showerror("Xəta", "Say düzgün deyil.")
#             return

#         if quantity < 1:
#             messagebox.showwarning("Xəbərdarlıq", "Say ən azı 1 olmalıdır.")
#             return

#         price = PIZZAS[name]["price"]
#         total = price * quantity
#         self.total_label.configure(text=f"Ümumi məbləğ: {total:.2f} AZN")