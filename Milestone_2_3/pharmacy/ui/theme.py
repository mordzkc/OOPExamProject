"""Centralized minimalistic theme and layout helpers for the tkinter UI."""
import tkinter as tk
from tkinter import ttk

# Minimalistic neutral & medical teal palette
BG_CANVAS = "#F8FAFC"       # Soft off-white window background
BG_SURFACE = "#FFFFFF"      # Pure white card and table surface
BG_SUBTLE = "#F1F5F9"       # Muted header / inactive tab surface
BORDER_COLOR = "#E2E8F0"    # Hairline divider border
TEXT_PRIMARY = "#0F172A"    # Deep slate primary text
TEXT_MUTED = "#64748B"      # Muted slate secondary labels
ACCENT = "#0F766E"          # Calm medical teal primary accent
ACCENT_HOVER = "#115E59"    # Darker teal hover/active state
ACCENT_SOFT = "#CCFBF1"     # Soft teal selection highlight

# Semantic status colors
SUCCESS_FG = "#15803D"
SUCCESS_BG = "#DCFCE7"
WARNING_FG = "#92400E"
WARNING_BG = "#FEF3C7"
ERROR_FG = "#B91C1C"
ERROR_BG = "#FEE2E2"

FONT_FAMILY = "Helvetica"
FONT_BODY = (FONT_FAMILY, 10)
FONT_BOLD = (FONT_FAMILY, 10, "bold")
FONT_SMALL = (FONT_FAMILY, 9)
FONT_TITLE = (FONT_FAMILY, 11, "bold")
FONT_APP = (FONT_FAMILY, 12, "bold")


def apply_theme(root: tk.Tk) -> None:
    """Configure ttk styles for a clean, flat, minimalistic interface."""
    root.configure(bg=BG_CANVAS)
    style = ttk.Style(root)
    style.theme_use("clam")

    # Base frames and labels
    style.configure("TFrame", background=BG_CANVAS)
    style.configure("Card.TFrame", background=BG_SURFACE)
    style.configure("TopBar.TFrame", background=BG_SURFACE)

    style.configure("TLabel", background=BG_CANVAS, foreground=TEXT_PRIMARY, font=FONT_BODY)
    style.configure("Muted.TLabel", background=BG_CANVAS, foreground=TEXT_MUTED, font=FONT_SMALL)
    style.configure("Card.TLabel", background=BG_SURFACE, foreground=TEXT_PRIMARY, font=FONT_BODY)
    style.configure("CardMuted.TLabel", background=BG_SURFACE, foreground=TEXT_MUTED, font=FONT_SMALL)
    style.configure("CardTitle.TLabel", background=BG_SURFACE, foreground=TEXT_PRIMARY, font=FONT_TITLE)
    style.configure("SectionTitle.TLabel", background=BG_CANVAS, foreground=TEXT_PRIMARY, font=FONT_TITLE)
    style.configure("TopBar.TLabel", background=BG_SURFACE, foreground=TEXT_MUTED, font=FONT_SMALL)
    style.configure("AppTitle.TLabel", background=BG_SURFACE, foreground=TEXT_PRIMARY, font=FONT_APP)

    # Inputs
    style.configure(
        "TEntry",
        fieldbackground=BG_SURFACE,
        foreground=TEXT_PRIMARY,
        bordercolor=BORDER_COLOR,
        lightcolor=ACCENT,
        darkcolor=BORDER_COLOR,
        padding=(7, 5),
        font=FONT_BODY,
    )
    style.configure(
        "TCombobox",
        fieldbackground=BG_SURFACE,
        background=BG_SUBTLE,
        foreground=TEXT_PRIMARY,
        bordercolor=BORDER_COLOR,
        arrowcolor=TEXT_MUTED,
        padding=(7, 5),
        font=FONT_BODY,
    )
    style.map(
        "TCombobox",
        fieldbackground=[("readonly", BG_SURFACE)],
        selectbackground=[("readonly", BG_SURFACE)],
        selectforeground=[("readonly", TEXT_PRIMARY)],
    )

    # Buttons
    style.configure(
        "TButton",
        background=BG_SURFACE,
        foreground=TEXT_PRIMARY,
        bordercolor=BORDER_COLOR,
        lightcolor=BG_SURFACE,
        darkcolor=BORDER_COLOR,
        padding=(12, 5),
        font=FONT_BODY,
    )
    style.map(
        "TButton",
        background=[("active", BG_SUBTLE), ("pressed", BORDER_COLOR)],
        bordercolor=[("active", TEXT_MUTED)],
    )

    style.configure(
        "Accent.TButton",
        background=ACCENT,
        foreground="#FFFFFF",
        bordercolor=ACCENT,
        lightcolor=ACCENT,
        darkcolor=ACCENT,
        padding=(14, 5),
        font=FONT_BOLD,
    )
    style.map(
        "Accent.TButton",
        background=[("active", ACCENT_HOVER), ("pressed", ACCENT_HOVER)],
        foreground=[("active", "#FFFFFF")],
    )

    # Notebook & Tabs
    style.configure("TNotebook", background=BG_CANVAS, borderwidth=0, tabmargins=(0, 0, 0, 0))
    style.configure(
        "TNotebook.Tab",
        background=BG_SUBTLE,
        foreground=TEXT_MUTED,
        bordercolor=BORDER_COLOR,
        padding=(16, 8),
        font=FONT_BOLD,
    )
    style.map(
        "TNotebook.Tab",
        background=[("selected", BG_SURFACE), ("active", BG_SURFACE)],
        foreground=[("selected", ACCENT), ("active", TEXT_PRIMARY)],
        expand=[("selected", (0, 1, 0, 0))],
    )

    # Treeview tables
    style.configure(
        "Treeview",
        background=BG_SURFACE,
        fieldbackground=BG_SURFACE,
        foreground=TEXT_PRIMARY,
        bordercolor=BORDER_COLOR,
        lightcolor=BORDER_COLOR,
        darkcolor=BORDER_COLOR,
        rowheight=28,
        font=FONT_BODY,
    )
    style.configure(
        "Treeview.Heading",
        background=BG_SUBTLE,
        foreground=TEXT_MUTED,
        bordercolor=BORDER_COLOR,
        relief="flat",
        padding=(8, 6),
        font=FONT_BOLD,
    )
    style.map(
        "Treeview",
        background=[("selected", ACCENT_SOFT)],
        foreground=[("selected", TEXT_PRIMARY)],
    )
    style.map("Treeview.Heading", background=[("active", BORDER_COLOR)])


def make_card(parent, title: str | None = None, padding: tuple[int, int] = (14, 12)) -> ttk.Frame:
    """Create a flat white card container with a subtle 1px border."""
    outer = tk.Frame(
        parent,
        bg=BG_SURFACE,
        highlightbackground=BORDER_COLOR,
        highlightthickness=1,
        bd=0,
    )
    outer.pack(fill="x")
    inner = ttk.Frame(outer, style="Card.TFrame", padding=padding)
    inner.pack(fill="both", expand=True)
    if title:
        ttk.Label(inner, text=title, style="CardTitle.TLabel").pack(anchor="w", pady=(0, 8))
    body = ttk.Frame(inner, style="Card.TFrame")
    body.pack(fill="both", expand=True)
    return body
