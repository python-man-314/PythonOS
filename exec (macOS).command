echo Starting...
if [ -f ~/Desktop/PythonOS/boot.py ]; then
    cd ~/Desktop/PythonOS/
    python3 boot.py
elif [ -f "/media/tameem/Memorex USB/PythonOS/boot.py" ]; then
    cd "/media/tameem/Memorex USB/PythonOS/"
    python3 ./boot.py
elif [ -f "/Volumes/Memorex USB/PythonOS/boot.py" ]; then
    cd "/Volumes/Memorex USB/PythonOS"
    python3 ./boot.py
else
    echo Python file not found, check if the PythonOS folder is in ~/Desktop
fi