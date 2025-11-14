"""
Certificate Generator Desktop App (Tkinter + PyPDF2 + reportlab)
Save this file as certificate_generator.py and run with Python 3.8+ on Windows.
It lets you upload a PDF template, enter student details, preview and save filled PDFs.
To create an EXE: install PyInstaller and run:
    pip install pyinstaller
    pyinstaller --onefile --noconsole certificate_generator.py
This will create dist\certificate_generator.exe
"""

import tkinter as tk
from tkinter import filedialog, messagebox
from tkinter import ttk
from pathlib import Path
from io import BytesIO
import os
import datetime

# Try imports, if missing show info
try:
    from PyPDF2 import PdfReader, PdfWriter
    from reportlab.pdfgen import canvas
except Exception as e:
    raise SystemExit("Required libraries missing. Please run:\n\npip install PyPDF2 reportlab\n\nand run the script again.")


class CertApp:
    def __init__(self, root):
        self.root = root
        root.title("Certificate Generator")
        root.geometry("640x500")
        self.template_path = None
        self.last_output = None

        frm = ttk.Frame(root, padding=12)
        frm.pack(fill="both", expand=True)

        ttk.Label(frm, text="1) Template PDF:").grid(column=0, row=0, sticky="w")
        self.template_label = ttk.Label(frm, text="No file selected", foreground="gray")
        self.template_label.grid(column=0, row=1, columnspan=3, sticky="w")
        ttk.Button(frm, text="Browse PDF", command=self.browse_pdf).grid(column=3, row=1, sticky="e")

        ttk.Separator(frm).grid(column=0, row=2, columnspan=4, sticky="ew", pady=8)

        ttk.Label(frm, text="2) Student details").grid(column=0, row=3, sticky="w")
        ttk.Label(frm, text="Name:").grid(column=0, row=4, sticky="e")
        self.name_var = tk.StringVar()
        ttk.Entry(frm, textvariable=self.name_var, width=40).grid(column=1, row=4, columnspan=3, sticky="w")

        ttk.Label(frm, text="Course:").grid(column=0, row=5, sticky="e")
        self.course_var = tk.StringVar()
        ttk.Entry(frm, textvariable=self.course_var, width=40).grid(column=1, row=5, columnspan=3, sticky="w")

        ttk.Label(frm, text="Date:").grid(column=0, row=6, sticky="e")
        self.date_var = tk.StringVar(value=datetime.date.today().strftime("%d-%m-%Y"))
        ttk.Entry(frm, textvariable=self.date_var, width=20).grid(column=1, row=6, sticky="w")

        ttk.Label(frm, text="Certificate No:").grid(column=2, row=6, sticky="e")
        self.cert_var = tk.StringVar()
        ttk.Entry(frm, textvariable=self.cert_var, width=18).grid(column=3, row=6, sticky="w")

        ttk.Separator(frm).grid(column=0, row=7, columnspan=4, sticky="ew", pady=8)

        # Position controls
        ttk.Label(frm, text="3) Position & Font (adjust if alignment off)").grid(column=0, row=8, sticky="w")
        ttk.Label(frm, text="Name Y (% page height):").grid(column=0, row=9, sticky="e")
        self.namey_var = tk.DoubleVar(value=62.0)
        ttk.Scale(frm, variable=self.namey_var, from_=0, to=100, orient="horizontal", length=200).grid(column=1, row=9, sticky="w")
        ttk.Label(frm, text="Font size:").grid(column=2, row=9, sticky="e")
        self.font_var = tk.IntVar(value=36)
        ttk.Spinbox(frm, from_=8, to=120, textvariable=self.font_var, width=6).grid(column=3, row=9, sticky="w")

        ttk.Separator(frm).grid(column=0, row=10, columnspan=4, sticky="ew", pady=8)

        btn_frame = ttk.Frame(frm)
        btn_frame.grid(column=0, row=11, columnspan=4, pady=6)
        ttk.Button(btn_frame, text="Generate PDF", command=self.generate_pdf).grid(column=0, row=0, padx=6)
        ttk.Button(btn_frame, text="Open Last PDF", command=self.open_last).grid(column=1, row=0, padx=6)
        ttk.Button(btn_frame, text="Help / Build EXE", command=self.show_help).grid(column=2, row=0, padx=6)
        ttk.Button(btn_frame, text="Exit", command=root.quit).grid(column=3, row=0, padx=6)

        ttk.Label(frm, text=\"\"\"\nTip: If the name does not align, adjust 'Name Y' (percent) and Font size then Generate again.\n\"\"\", foreground=\"gray\").grid(column=0, row=12, columnspan=4, sticky=\"w\", pady=6)

    def browse_pdf(self):
        p = filedialog.askopenfilename(filetypes=[('PDF files','*.pdf')])
        if p:
            self.template_path = Path(p)
            self.template_label.config(text=str(self.template_path))

    def create_overlay_stream(self, w, h, name, course, date_text, cert_no, name_y_percent, font_size):
        packet = BytesIO()
        c = canvas.Canvas(packet, pagesize=(w, h))
        # convert percent to y coordinate
        y = (name_y_percent / 100.0) * h
        x = w * 0.5
        c.setFont(\"Helvetica-Bold\", font_size)
        c.drawCentredString(x, y, name)
        c.setFont(\"Helvetica\", max(12, int(font_size*0.6)))
        c.drawCentredString(x, y - font_size*1.4, course)
        c.setFont(\"Helvetica\", 12)
        c.drawString(w*0.12, h*0.18, cert_no)
        c.drawString(w*0.75, h*0.18, date_text)
        c.save()
        packet.seek(0)
        return packet

    def generate_pdf(self):
        if not self.template_path:
            messagebox.showerror(\"Error\", \"Please select a template PDF first.\")
            return
        try:
            reader = PdfReader(str(self.template_path))
            page = reader.pages[0]
            w = float(page.mediabox.width)
            h = float(page.mediabox.height)
            name = self.name_var.get().strip().upper() or \"STUDENT NAME\"
            course = self.course_var.get().strip() or \"COURSE / PROGRAM\"
            date_text = self.date_var.get().strip() or \"\"\n            \n            cert_no = self.cert_var.get().strip() or \"\"\n            font_size = int(self.font_var.get())\n            name_y_percent = float(self.namey_var.get())\n\n            overlay = self.create_overlay_stream(w, h, name, course, date_text, cert_no, name_y_percent, font_size)\n            overlay_reader = PdfReader(overlay)\n            overlay_page = overlay_reader.pages[0]\n\n            # Merge\n            original = reader.pages[0]\n            try:\n                original.merge_page(overlay_page)\n            except Exception:\n                original.merge_page(overlay_page)\n\n            writer = PdfWriter()\n            writer.add_page(original)\n            for p in reader.pages[1:]:\n                writer.add_page(p)\n\n            out_path = self.template_path.with_name(self.template_path.stem + \"_filled.pdf\")\n            with open(out_path, 'wb') as f:\n                writer.write(f)\n\n            self.last_output = out_path\n            messagebox.showinfo(\"Success\", f\"Generated: {out_path}\")\n        except Exception as e:\n            messagebox.showerror(\"Error\", f\"Generation failed: {e}\")\n\n    def open_last(self):\n        if not self.last_output:\n            messagebox.showwarning(\"No file\", \"No generated PDF yet.\")\n            return\n        try:\n            os.startfile(str(self.last_output))\n        except Exception:\n            messagebox.showinfo(\"Open file\", f\"File saved at: {self.last_output}\")\n\n    def show_help(self):\n        txt = (\"To build a Windows EXE: 1) Install PyInstaller: pip install pyinstaller\\n\"\n               \"2) Run: pyinstaller --onefile --noconsole certificate_generator.py\\n\"\n               \"3) The EXE will be in the dist folder.\\n\\n\"\n               \"If you face issues, run the script directly with Python after installing PyPDF2 and reportlab:\")\n        messagebox.showinfo(\"Help - Build EXE\", txt)\n\n\nif __name__ == '__main__':\n    root = tk.Tk()\n    app = CertApp(root)\n    root.mainloop()\n