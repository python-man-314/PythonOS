## Get to know your files ##
- PythonOS - This is the folder that contains the startup Python file and the startup executable. 
- exec (Linux).sh - This is the file that runs the program on Linux. Requires extra setup (see below).
- exec (Windows).exe - This is the Windows standalone executable. It does not require extra setup.
- exec (macOS).command - This is the macOS version of the executable script. Requires extra setup (see below).
- boot.py - Contains the startup code.
- assets - Contains the actual OS code.
- modules - Empty for now...

## Release Notes ##
- We finally added Windows support! 

## How to set up PyOS ##
1. Install NumPy:
   - Windows: NumPy is already embedded into the `exec (Windows).exe` file. You do not need to install Python or NumPy manually.
   - macOS: `python3 -m pip install --user numpy`
   - Linux: `sudo apt install python3-numpy`

2. Place the "PythonOS" folder on your Desktop (MAJOR REQUIREMENT FOR macOS OR LINUX USERS):
   `exec (Linux).sh` and `exec (macOS).command` will not open the program if you place the folder anywhere else.

3. Run the following commands (Linux/macOS ONLY for first-time setup):
   - `cd ~/Desktop/PythonOS` 
   - Linux users: `chmod +x "exec (Linux).sh"`
   - macOS users: `chmod +x "exec (macOS).command"`

4. Run the application:
   - Windows: Simply double-click `exec (Windows).exe`.
   - Linux: Double-click `exec (Linux).sh`, or run `./"exec (Linux).sh"` or `"~/Desktop/PythonOS/exec (Linux).sh"` in your terminal. (Note: If it opens in a text editor, right-click it and select "Run as program").
   - macOS: Double-click `exec (macOS).command`.

5. macOS Users: If Gatekeeper/Quarantine blocks you (Error: *"exec (macOS).command is damaged and can't be opened. You should move it to the Trash"*), run this command in your Terminal:
   `xattr -cr "~/Desktop/PythonOS/exec (macOS).command"`

You're all set!
