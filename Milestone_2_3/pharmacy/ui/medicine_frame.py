"""Screen S-02: register a medicine and list all medicines."""
import tkinter as tk
from tkinter import ttk

from .theme import BG_SURFACE, BORDER_COLOR, ERROR_BG, ERROR_FG, WARNING_BG, WARNING_FG, make_card
from .validators import parse_price, parse_whole_number, required

CATEGORIES = ("ORDINARY", "CONTROLLED", "NARCOTIC")


class MedicineFrame(ttk.Frame):
    def __init__(self, parent, app):
        super().__init__(parent, padding=16)
        self.app = app
        self.code, self.name = tk.StringVar(), tk.StringVar()
        self.price, self.reorder = tk.StringVar(), tk.StringVar(value="0")
        self.category = tk.StringVar(value=CATEGORIES[0])
        self.search_var = tk.StringVar()
        self.search_var.trace_add("write", lambda *_: self.refresh())

        form = make_card(self, title="Register medicine")
        fields = (
            ("Code", self.code, 12),
            ("Medicine name", self.name, 30),
            ("Unit price (UGX)", self.price, 14),
            ("Reorder level", self.reorder, 10),
        )
        for col, (label, var, width) in enumerate(fields):
            ttk.Label(form, text=label, style="CardMuted.TLabel").grid(row=0, column=col, sticky="w", padx=(0, 10))
            entry = ttk.Entry(form, textvariable=var, width=width)
            entry.grid(row=1, column=col, sticky="we", padx=(0, 10), pady=(3, 0))
            entry.bind("<Return>", lambda _e: self.on_register())

        ttk.Label(form, text="Category", style="CardMuted.TLabel").grid(row=0, column=4, sticky="w", padx=(0, 12))
        ttk.Combobox(
            form,
            textvariable=self.category,
            values=CATEGORIES,
            state="readonly",
            width=15,
        ).grid(row=1, column=4, sticky="we", padx=(0, 12), pady=(3, 0))

        ttk.Button(form, text="Register", style="Accent.TButton", command=self.on_register).grid(
            row=1, column=5, sticky="e", pady=(3, 0)
        )
        form.columnconfigure(1, weight=1)

        # Toolbar above catalogue
        toolbar = ttk.Frame(self)
        toolbar.pack(fill="x", pady=(16, 8))
        ttk.Label(toolbar, text="Medicine catalogue", style="SectionTitle.TLabel").pack(side="left")
        ttk.Entry(toolbar, textvariable=self.search_var, width=26).pack(side="right")
        ttk.Label(toolbar, text="Filter:", style="Muted.TLabel").pack(side="right", padx=(0, 6))

        # Table container with hairline border
        table_wrap = tk.Frame(self, bg=BG_SURFACE, highlightbackground=BORDER_COLOR, highlightthickness=1, bd=0)
        table_wrap.pack(fill="both", expand=True)

        cols = ("code", "name", "category", "price", "reorder")
        self.tree = ttk.Treeview(table_wrap, columns=cols, show="headings", height=14)
        spec = (
            ("code", "Code", 100, "w", False),
            ("name", "Name", 300, "w", True),
            ("category", "Category", 130, "w", False),
            ("price", "Unit price (UGX)", 140, "e", False),
            ("reorder", "Reorder level", 120, "e", False),
        )
        for col, text, width, anchor, stretch in spec:
            self.tree.heading(col, text=text, anchor=anchor)
            self.tree.column(col, width=width, anchor=anchor, stretch=stretch)

        self.tree.tag_configure("CONTROLLED", background=WARNING_BG, foreground=WARNING_FG)
        self.tree.tag_configure("NARCOTIC", background=ERROR_BG, foreground=ERROR_FG)
        self.tree.pack(fill="both", expand=True)

    def on_register(self):
        def action():
            # Text is converted here; the domain then enforces price > 0, unique code and so on.
            code = required(self.code.get(), "Medicine code")
            self.app.svc.medicines.register(
                code,
                required(self.name.get(), "Medicine name"),
                parse_price(self.price.get()),
                parse_whole_number(self.reorder.get(), "Reorder level"),
                self.category.get(),
            )
            return f"Medicine {code.upper()} registered."

        if self.app.run(action, "Registration rejected"):
            for var in (self.code, self.name, self.price):
                var.set("")
            self.reorder.set("0")
            self.app.refresh_all()

    def refresh(self):
        query = self.search_var.get().strip().lower()
        self.tree.delete(*self.tree.get_children())
        for m in self.app.svc.repos.medicines.list():
            if query and query not in m.code.lower() and query not in m.name.lower() and query not in m.category.lower():
                continue
            self.tree.insert(
                "",
                "end",
                tags=(m.category,),
                values=(m.code, m.name, m.category, f"{m.unit_price:,.0f}", m.reorder_level),
            )
