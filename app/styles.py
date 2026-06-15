from tkinter import ttk

COLORS = {
    'bg_main': "#1E1E1E",
    'bg_secondary': "#252526",
    'bg_card': "#2D2D30",
    'fg_main': "#D4D4D4",
    'fg_header': "#FFFFFF",
    'fg_muted': "#858585",
    'accent': "#007ACC",
    'border': "#3E3E42"
}


def setup_styles(root):
    style = ttk.Style()
    style.theme_use('clam')

    root.configure(bg=COLORS['bg_main'])

    style.configure("TNotebook", background=COLORS['bg_main'], borderwidth=0)
    style.configure("TNotebook.Tab",
                    background=COLORS['bg_secondary'],
                    foreground=COLORS['fg_main'],
                    padding=[20, 10],
                    font=('Arial', 11, 'bold'))
    style.map("TNotebook.Tab",
              background=[("selected", COLORS['bg_card'])],
              foreground=[("selected", COLORS['accent'])])

    style.configure("TFrame", background=COLORS['bg_main'])
    style.configure("TLabel",
                    background=COLORS['bg_main'],
                    foreground=COLORS['fg_main'],
                    font=('Arial', 11))
    style.configure("Header.TLabel",
                    font=('Arial', 20, 'bold'),
                    foreground=COLORS['fg_header'],
                    background=COLORS['bg_main'])
    style.configure("SubHeader.TLabel",
                    font=('Arial', 12),
                    foreground=COLORS['fg_muted'],
                    background=COLORS['bg_main'])