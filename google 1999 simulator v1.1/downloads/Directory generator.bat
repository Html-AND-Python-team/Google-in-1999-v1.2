@echo off
title Directory generator A-Z

echo ==========================
echo   AUTOMATIZED SCRIPT
echo ==========================

:: Mostrar la fecha y hora
echo Date: %date%
echo Hour: %time%

:: Crear una carpeta
set carpeta=a b c d e f g h i j k l m n o p q r s t u v w x y z
if not exist %carpeta% (
    mkdir %carpeta%
    echo Directory created: %carpeta%
) else (
    echo Directory already exists
)
pause
:: Crear un archivo de texto dentro
echo Hello this is a new text archive > %carpeta%\archive.txt
echo Archive created

:: Listar archivos
echo.
echo Contnent of directory:
dir %carpeta%

:: Pausa final
pause