# 🚀 Script para Abertura Múltipla de Aplicativos (Windows)

Este é um script em lote (`.bat`) desenvolvido para automatizar e agilizar a inicialização de diversos aplicativos nativos e utilitários do Windows de uma só vez.

---

## 🛠️ O que o script abre?

Ao ser executado, o script abre simultaneamente:
* 🧮 **Calculadora** (`calc.exe`)
* 💻 **Prompt de Comando** (`cmd.exe`)
* 📅 **Agendador de Tarefas** (`taskschd.msc`)
* ⏰ **Relógio do Windows** (`ms-clock:`)
* 📁 **Pasta System32**
* 📝 **Bloco de Notas** (`notepad`)

---

## 📋 Código do Script

```cmd
@echo off
start "" "C:\Windows\System32\calc.exe"
start "" "C:\WINDOWS\system32\cmd.exe"
start "" "C:\Windows\System32\taskschd.msc"
start ms-clock:
start "" "C:\Windows\System32"
notepad
