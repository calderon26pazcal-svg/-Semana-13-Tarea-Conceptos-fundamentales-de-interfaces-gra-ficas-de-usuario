import tkinter as tk
import sys
import os

# Agregar la carpeta raíz al path para importar los módulos correctamente
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

from ui.app_tkinter import AppTkinter


def main():
    root = tk.Tk()
    app = AppTkinter(root)
    root.mainloop()


if __name__ == "__main__":
    main()
