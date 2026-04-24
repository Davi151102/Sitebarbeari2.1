import streamlit as st
import streamlit.components.v1 as components

# Configuração da página para ocupar a tela toda
st.set_page_config(page_title="App Barbearia", layout="centered")

# O seu código HTML vai aqui dentro desta variável
html_code = """
<!DOCTYPE html>
<html lang="pt-br">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <style>
        :root { --primary: #d4af37; --dark: #1a1a1a; --light: #f4f4f4; }
        body { font-family: sans-serif; background: var(--light); margin: 0; padding: 10px; }
        .container { max-width: 100%; background: white; padding: 20px; border-radius: 15px; box-shadow: 0 5px 15px rgba(0,0,0,0.1); }
        h2 { text-align: center; color: var(--dark); border-bottom: 2px solid var(--primary); padding-bottom: 10px; }
        .section { margin-bottom: 20px; }
        label { display: block; font-weight: bold; margin-bottom: 8px; color: #555; }
        select, input { width: 100%; padding: 12px; border: 1px solid #ddd; border-radius: 8px; font-size: 16px; }
        .grid-horarios { display: grid; grid-template-columns: repeat(3, 1fr); gap: 10px; }
        .hora-btn { border: 1px solid var(--primary); padding: 10px; border-radius: 5px; cursor: pointer; text-align: center; }
        .selected { background: var(--primary) !important; color: white; }
        .btn-confirmar { width: 100%; background: var(--dark); color: var(--primary); border: none; padding: 15px; font-size: 18px; font-weight: bold; border-radius: 8px; margin-top: 10px; }
    </style>
</head>
<body>
<div class="container">
    <h2>Agende seu Horário</h2>
    <div class="section">
        <label>Serviço:</label>
        <select id="servico">
            <option>Corte Social - R$ 40,00</option>
            <option>Barba Completa - R$ 30,00</option>
            <option>Combo Cabelo + Barba - R$ 60,00</option>
        </select>
    </div>
    <div class="section">
        <label>Data:</label>
        <input type="date" id="data">
    </div>
    <div class="section">
        <label>Horários:</label>
        <div class="grid-horarios">
            <div class="hora-btn" onclick="this.parentElement.querySelectorAll('.hora-btn').forEach(b=>b.style.background='white'); this.style.background='#d4af37';">09:00</div>
            <div class="hora-btn" onclick="this.parentElement.querySelectorAll('.hora-btn').forEach(b=>b.style.background='white'); this.style.background='#d4af37';">10:00</div>
            <div class="hora-btn" onclick="this.parentElement.querySelectorAll('.hora-btn').forEach(b=>b.style.background='white'); this.style.background='#d4af37';">11:00</div>
            <div class="hora-btn" onclick="this.parentElement.querySelectorAll('.hora-btn').forEach(b=>b.style.background='white'); this.style.background='#d4af37';">14:00</div>
            <div class="hora-btn" onclick="this.parentElement.querySelectorAll('.hora-btn').forEach(b=>b.style.background='white'); this.style.background='#d4af37';">15:00</div>
            <div class="hora-btn" onclick="this.parentElement.querySelectorAll('.hora-btn').forEach(b=>b.style.background='white'); this.style.background='#d4af37';">16:00</div>
        </div>
    </div>
    <button class="btn-confirmar" onclick="alert('Horário reservado com sucesso!')">Confirmar</button>
</div>
</body>
</html>
"""

# Comando que faz o Streamlit "ler" o HTML corretamente
components.html(html_code, height=600, scrolling=True)
