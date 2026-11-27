@echo off
REM cmd.exe has no floating point or sin(). This batch file is the Windows *driver*:
REM it runs the Python reference kernel and the PowerShell kernel and compares them.
python ..\python\kernel.py > out_py.csv
powershell -NoProfile -File ..\powershell\kernel.ps1 > out_ps.csv
fc out_py.csv out_ps.csv && echo kernels agree
