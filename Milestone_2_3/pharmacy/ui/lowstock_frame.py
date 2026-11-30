"""Screen S-05: low-stock report for one branch or all branches."""
import tkinter as tk
from tkinter import ttk

from .theme import BG_SURFACE, BORDER_COLOR, ERROR_BG, ERROR_FG, WARNING_BG, WARNING_FG

SCOPES = ("Selected branch", "All branches")


class LowStockFrame(ttk.Frame):
    def __init__(self, parent, app):
        super().__init__(parent, padding=16)
        self.app = app
        self.scope = tk.StringVar(value=SCOPES[1])
        self.summary = tk.StringVar()

        top = ttk.Frame(self)
        top.pack(fill="x", pady=(0, 12))
        ttk.Label(top, text="Scope:", style="Muted.TLabel").pack(side="left")
        box = ttk.Combobox(top, textvariable=self.scope, values=SCOPES, state="readonly", width=18)
        box.pack(side="left", padx=(6, 8))
        box.bind("<<ComboboxSelected>>", lambda _e: self.refresh())
        ttk.Button(top, text="Refresh", command=self.refresh).pack(side="left")
        ttk.Label(top, textvariable=self.summary, style="SectionTitle.TLabel").pack(side="right")

        table_wrap = tk.Frame(self, bg=BG_SURFACE, highlightbackground=BORDER_COLOR, highlightthickness=1, bd=0)
        table_wrap.pack(fill="both", expand=True)

        cols = ("branch", "code", "name", "qty", "reorder", "severity", "suggest")
        self.tree = ttk.Treeview(table_wrap, columns=cols, show="headings", height=16)
        spec = (
            ("branch", "Branch", 80, "w", False),
            ("code", "Code", 95, "w", False),
            ("name", "Medicine", 260, "w", True),
            ("qty", "In stock", 95, "e", False),
            ("reorder", "Reorder level", 115, "e", False),
            ("severity", "Severity", 100, "w", False),
            ("suggest", "Suggested order", 130, "e", False),
        )
        for col, text, width, anchor, stretch in spec:
            self.tree.heading(col, text=text, anchor=anchor)
            self.tree.column(col, width=width, anchor=anchor, stretch=stretch)

        self.tree.tag_configure("CRITICAL", background=ERROR_BG, foreground=ERROR_FG)
        self.tree.tag_configure("LOW", background=WARNING_BG, foreground=WARNING_FG)
        self.tree.pack(fill="both", expand=True)

    def refresh(self):
        self.tree.delete(*self.tree.get_children())
        branch = None
        if self.scope.get() == SCOPES[0] and self.app.branch_var.get():
            branch = self.app.current_branch_id
        names = {m.code: m.name for m in self.app.svc.repos.medicines.list()}
        items = self.app.svc.stock.low_stock(branch)
        for i in items:
            self.tree.insert(
                "",
                "end",
                tags=(i.severity.value,),
                values=(
                    i.branch_id,
                    i.medicine_code,
                    names.get(i.medicine_code, ""),
                    i.quantity,
                    i.reorder_level,
                    i.severity.value,
                    f"+{i.suggested_reorder}",
                ),
            )
        critical = sum(1 for i in items if i.severity.value == "CRITICAL")
        self.summary.set(f"{len(items)} item(s) need attention, {critical} critical")
