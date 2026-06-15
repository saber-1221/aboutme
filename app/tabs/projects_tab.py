import tkinter as tk
from tkinter import ttk
from ..styles import COLORS
from ..utils.helpers import load_image, open_url


class ProjectsTab:

    def __init__(self, parent):
        self.frame = ttk.Frame(parent)
        self.images = {}
        self._setup_ui()

    def _setup_ui(self):
        self.frame.columnconfigure(0, weight=1)
        self.frame.rowconfigure(1, weight=1)

        ttk.Label(self.frame,
                  text="Мои проекты и навыки",
                  style="Header.TLabel").grid(row=0, column=0, pady=(20, 15), sticky='w', padx=30)

        canvas_frame = tk.Frame(self.frame, bg=COLORS['bg_main'])
        canvas_frame.grid(row=1, column=0, sticky='nsew', padx=30, pady=(0, 15))
        canvas_frame.columnconfigure(0, weight=1)
        canvas_frame.rowconfigure(0, weight=1)

        canvas = tk.Canvas(canvas_frame, bg=COLORS['bg_main'], highlightthickness=0)
        canvas.grid(row=0, column=0, sticky='nsew')

        scrollbar = ttk.Scrollbar(canvas_frame, orient="vertical", command=canvas.yview)
        scrollbar.grid(row=0, column=1, sticky='ns')

        list_frame = tk.Frame(canvas, bg=COLORS['bg_main'])
        list_frame.columnconfigure(0, weight=1)

        canvas_window = canvas.create_window((0, 0), window=list_frame, anchor="nw")

        def configure_scrollbar(event):
            canvas.configure(scrollregion=canvas.bbox("all"))

        list_frame.bind('<Configure>', configure_scrollbar)

        def on_canvas_configure(event):
            canvas.itemconfig(canvas_window, width=event.width)

        canvas.bind('<Configure>', on_canvas_configure)

        projects = [
            ("Десктопное портфолио (Tkinter)",
             "Современное десктопное приложение для демонстрации навыков. Адаптивная верстка, единый стиль, интуитивный интерфейс.",
             "butterfly.png"),
            ("Написание grpc-сервисов",
             "Написание сервисов, веб-приложений с использованием современных инструментов и систем",
             "mascot.png"),
            ("Разработка и архитектура",
             "Проектирование структуры приложений, работа с базами данных и создание чистого, поддерживаемого кода.",
             None)
        ]

        for i, (title, desc, img_file) in enumerate(projects):
            self._create_project_card(list_frame, i, title, desc, img_file)

        gh_frame = tk.Frame(self.frame, bg=COLORS['bg_main'])
        gh_frame.grid(row=2, column=0, sticky='ew', padx=30, pady=(0, 30))

        tk.Label(gh_frame,
                 text="Больше работ на GitHub:",
                 bg=COLORS['bg_main'],
                 fg=COLORS['fg_main'],
                 font=('Arial', 12)).pack(side='left', padx=(0, 10))

        link = tk.Label(gh_frame,
                        text="github.com/saber-1221",
                        bg=COLORS['bg_main'],
                        fg=COLORS['accent'],
                        font=('Arial', 12, 'bold', 'underline'),
                        cursor="hand2")
        link.pack(side='left')
        link.bind("<Button-1>", lambda e: open_url("https://github.com/saber-1221"))

    def _create_project_card(self, parent, row, title, desc, img_file):
        proj_frame = tk.Frame(parent,
                              bg=COLORS['bg_card'],
                              highlightbackground=COLORS['border'],
                              highlightthickness=1)
        proj_frame.grid(row=row, column=0, sticky='ew', pady=8, ipady=15, ipadx=15, padx=10)
        proj_frame.columnconfigure(1, weight=1)

        if img_file:
            img = load_image(img_file, size=(100, 100))
            if img:
                img_label = tk.Label(proj_frame,
                                     image=img,
                                     bg=COLORS['bg_card'])
                img_label.grid(row=0, column=0, rowspan=2, padx=(15, 15), pady=15, sticky='n')
                img_label.image = img
                self.images[f"proj_{row}"] = img

        tk.Label(proj_frame,
                 text=title,
                 bg=COLORS['bg_card'],
                 fg=COLORS['accent'],
                 font=('Arial', 13, 'bold'),
                 anchor='w').grid(row=0, column=1, sticky='w', padx=(0, 15), pady=(15, 5))

        desc_label = tk.Label(proj_frame,
                              text=desc,
                              bg=COLORS['bg_card'],
                              fg=COLORS['fg_main'],
                              font=('Arial', 11),
                              anchor='w',
                              justify='left',
                              wraplength=500)
        desc_label.grid(row=1, column=1, sticky='w', padx=(0, 15), pady=(0, 15))