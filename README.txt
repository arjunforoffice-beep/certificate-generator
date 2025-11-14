Certificate Generator Desktop App (Windows)
-------------------------------------------
What's included:
- certificate_generator.py : The main Python GUI script (Tkinter)
- requirements.txt : Python libraries required
- README.txt : Instructions to run and to create an EXE using PyInstaller

Run directly (no EXE):
1. Install Python 3.8+ on your Windows machine (from python.org).
2. Open Command Prompt and create or activate a venv (recommended):
     python -m venv venv
     venv\Scripts\activate
3. Install required libraries:
     pip install -r requirements.txt
4. Run the app:
     python certificate_generator.py
5. In the app, click 'Browse PDF' to select your template, fill details and click 'Generate PDF'.

Create a single-file EXE (PyInstaller):
1. Ensure requirements are installed (step 3 above).
2. Install PyInstaller:
     pip install pyinstaller
3. Build EXE:
     pyinstaller --onefile --noconsole certificate_generator.py
   - This creates a 'dist' folder containing certificate_generator.exe
4. Copy the EXE to other Windows machines (no Python required).

Notes & Troubleshooting:
- If the certificate text is misaligned, adjust 'Name Y (%)' and 'Font size' in the GUI and generate again.
- The app overlays text on the first page of your template PDF.
- If your template uses complex fonts or is secured, try saving a copy or printing to PDF first.
