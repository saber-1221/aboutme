import tkinter as tk
from tkinter import ttk
from .styles import setup_styles
from .tabs.about_tab import AboutTab
from .tabs.projects_tab import ProjectsTab
from .tabs.contacts_tab import ContactsTab


class PortfolioApp:

    def __init__(self, root):
        self.root = root
        self.root.title("Портфолио - Обидин Владислав")
        self.root.geometry("850x650")
        self.root.minsize(750, 550)

        setup_styles(root)

        self.notebook = ttk.Notebook(root)
        self.notebook.pack(fill='both', expand=True, padx=15, pady=15)

        self.create_tabs()

    def create_tabs(self):
        about_tab = AboutTab(self.notebook)
        self.notebook.add(about_tab.frame, text="  О себе  ")

        projects_tab = ProjectsTab(self.notebook)
        self.notebook.add(projects_tab.frame, text="  Проекты  ")

        contacts_tab = ContactsTab(self.notebook)
        self.notebook.add(contacts_tab.frame, text="  Ваши данные  ")