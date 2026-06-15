import tkinter as tk
from tkinter import ttk
from ..styles import COLORS
from ..utils.helpers import load_image


class AboutTab:

    def __init__(self, parent):
        self.frame = ttk.Frame(parent)
        self.profile_image = None
        self._setup_ui()

    def _setup_ui(self):
        self.frame.columnconfigure(0, weight=1)
        self.frame.columnconfigure(1, weight=1)
        self.frame.rowconfigure(2, weight=1)

        ttk.Label(self.frame,
                  text="Обидин Владислав Денисович",
                  style="Header.TLabel").grid(row=0, column=0, columnspan=2, pady=(20, 5), sticky='w', padx=30)

        ttk.Label(self.frame,
                  text="18 лет • Самара • Разработчик",
                  style="SubHeader.TLabel").grid(row=1, column=0, columnspan=2, pady=(0, 20), sticky='w', padx=30)

        image_frame = tk.Frame(self.frame, bg=COLORS['bg_main'])
        image_frame.grid(row=2, column=0, sticky='nsew', padx=(30, 15), pady=(0, 30))
        image_frame.columnconfigure(0, weight=1)
        image_frame.rowconfigure(0, weight=1)

        self.profile_image = load_image("profile.png", size=(300, 400))

        if self.profile_image:
            profile_label = tk.Label(image_frame,
                                     image=self.profile_image,
                                     bg=COLORS['bg_main'])
            profile_label.grid(row=0, column=0, sticky='n')
            profile_label.image = self.profile_image
        else:
            placeholder = tk.Label(image_frame,
                                   text="[Фото]",
                                   bg=COLORS['bg_card'],
                                   fg=COLORS['fg_muted'],
                                   font=('Arial', 14),
                                   width=20,
                                   height=15)
            placeholder.grid(row=0, column=0, sticky='n')

        text_frame = tk.Frame(self.frame,
                              bg=COLORS['bg_card'],
                              highlightbackground=COLORS['border'],
                              highlightthickness=1)
        text_frame.grid(row=2, column=1, sticky='nsew', padx=(15, 30), pady=(0, 30))
        text_frame.columnconfigure(0, weight=1)
        text_frame.rowconfigure(0, weight=1)

        bio_text = tk.Text(text_frame,
                           wrap='word',
                           bg=COLORS['bg_card'],
                           fg=COLORS['fg_main'],
                           font=('Arial', 12),
                           bd=0,
                           highlightthickness=0,
                           padx=20,
                           pady=20,
                           spacing2=4)
        bio_text.grid(row=0, column=0, sticky='nsew')

        content = """Привет! Меня зовут Владислав. Я целеустремленный и ответственный специалист, который не боится трудностей и всегда готов к новым задачам. 

Моя главная цель - постоянное развитие. Я быстро учусь, легко адаптируюсь к новым условиям и всегда довожу начатое до конца. Для меня не существует нерешаемых задач, есть лишь задачи, требующие чуть больше времени и внимания к деталям.

Помимо работы за компьютером, я активно занимаюсь спортом. Это помогает мне поддерживать отличную физическую форму, развивать дисциплину и выносливость, это безусловно, положительно сказывается на моей продуктивности и навыке преодолевать любые препятствия.

Я умею работать как самостоятельно, так и в команде. Всегда открыт к конструктивной критике, новым знаниям и интересным проектам. Готов прикладывать максимум усилий для достижения общих целей и создания качественных продуктов."""

        bio_text.insert('1.0', content)
        bio_text.configure(state='disabled')