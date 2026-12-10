#Faça um programa em python que abra e reproduza o áudio de um arquivo MP3.

from pathlib import Path

from playsound3 import playsound

arquivo_mp3 = Path(__file__).with_name("Deathwish - akiaura.mp3")
playsound(str(arquivo_mp3))