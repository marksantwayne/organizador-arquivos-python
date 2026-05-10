#!/usr/bin/env python3
"""
Organizador de Arquivos v1.0
Autor: Marcos Santos (marksantwayne)
Objetivo: Organizar arquivos de uma pasta por tipo/extensão automaticamente.
"""

import os
import shutil

CATEGORIAS = {
    'Imagens': ['.jpg', '.jpeg', '.png', '.gif', '.bmp', '.svg'],
    'Documentos': ['.pdf', '.doc', '.docx', '.txt', '.xlsx', '.xls', '.ppt'],
    'Videos': ['.mp4', '.avi', '.mkv', '.mov'],
    'Musicas': ['.mp3', '.wav', '.flac', '.aac'],
    'Codigo': ['.py', '.js', '.html', '.css', '.c', '.cpp', '.java', '.cs'],
    'Compactados': ['.zip', '.rar', '.7z', '.tar']
}

def categorizar_arquivo(nome):
    _, ext = os.path.splitext(nome)
    for cat, extensoes in CATEGORIAS.items():
        if ext.lower() in extensoes:
            return cat
    return 'Outros'

def organizar(pasta):
    print(f" Organizando: {pasta}")
    movidos = 0
    
    for arquivo in os.listdir(pasta):
        if os.path.isfile(os.path.join(pasta, arquivo)):
            if arquivo == __file__.split('/')[-1] or arquivo.startswith('.'):
                continue
            
            cat = categorizar_arquivo(arquivo)
            dest = os.path.join(pasta, cat)
            
            if not os.path.exists(dest):
                os.makedirs(dest)
                print(f"  Pasta criada: {cat}")
            
            try:
                shutil.move(os.path.join(pasta, arquivo), 
                           os.path.join(dest, arquivo))
                print(f"  {arquivo} -> {cat}/")
                movidos += 1
            except Exception as e:
                print(f"  Erro em {arquivo}: {e}")
    
    print(f"\n {movidos} arquivos organizados!")

def main():
    print(" ORGANIZADOR DE ARQUIVOS v1.0")
    print("-" * 35)
    
    pasta = input("Digite o caminho da pasta (ou Enter para atual): ").strip()
    
    if not pasta:
        pasta = os.getcwd()
    
    if os.path.isdir(pasta):
        organizar(pasta)
    else:
        print("Pasta invalida!")

if __name__ == "__main__":
    main()
