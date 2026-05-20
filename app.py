"""
PROJETO 4 — Robô Monitor de Preços com Alerta WhatsApp
=======================================================
Demo funcional para portfólio 99Freelas.
Monitora produtos e envia alerta quando preço cai.
"""

from flask import Flask, render_template, jsonify, request
import random, os
from datetime import datetime, timedelta
from dotenv import load_dotenv

load_dotenv()
app = Flask(__name__)

# ── Produtos monitorados (demo) ──────────────────────────────────────────────
PRODUTOS = [
    {"id":1,"nome":"iPhone 15 Pro 256GB","loja":"Amazon","url":"#","preco_alvo":4500,
     "preco_atual":5200,"menor_preco":4800,"img":"📱"},
    {"id":2,"nome":"PlayStation 5 Slim","loja":"Kabum","url":"#","preco_alvo":2800,
     "preco_atual":3200,"menor_preco":2950,"img":"🎮"},
    {"id":3,"nome":"Nike Air Max 270","loja":"Netshoes","url":"#","preco_alvo":350,
     "preco_atual":480,"menor_preco":420,"img":"👟"},
    {"id":4,"nome":'Smart TV 65" 4K Samsung',"loja":"Magazine Luiza","url":"#",
     "preco_alvo":2200,"preco_atual":2800,"menor_preco":2400,"img":"📺"},
    {"id":5,"nome":"MacBook Air M3","loja":"Apple Store","url":"#","preco_alvo":7500,
     "preco_atual":9200,"menor_preco":8500,"img":"💻"},
    {"id":6,"nome":"AirPods Pro 2","loja":"iPlace","url":"#","preco_alvo":1500,
     "preco_atual":1900,"menor_preco":1650,"img":"🎧"},
]

def gerar_historico(preco_base):
    hoje = datetime.now()
    hist = []
    preco = preco_base * random.uniform(1.15, 1.35)
    for i in range(29, -1, -1):
        variacao = random.uniform(-0.04, 0.06)
        preco = max(preco_base * 0.9, preco * (1 + variacao))
        hist.append({
            "data": (hoje - timedelta(days=i)).strftime("%d/%m"),
            "preco": round(preco, 2)
        })
    return hist

ALERTAS = [
    {"produto":"Nike Air Max 270","loja":"Netshoes","preco_anterior":520,
     "preco_atual":420,"queda":"-19%","hora":"há 2 horas","via":"WhatsApp"},
    {"produto":'Smart TV 65" 4K',"loja":"Americanas","preco_anterior":3100,
     "preco_atual":2650,"queda":"-14%","hora":"há 5 horas","via":"WhatsApp"},
    {"produto":"AirPods Pro 2","loja":"iPlace","preco_anterior":1950,
     "preco_atual":1650,"queda":"-15%","hora":"ontem","via":"WhatsApp"},
    {"produto":"PlayStation 5","loja":"Kabum","preco_anterior":3400,
     "preco_atual":2950,"queda":"-13%","hora":"2 dias atrás","via":"WhatsApp"},
]

@app.route("/")
def index():
    return render_template("index.html",
        produtos=PRODUTOS, alertas=ALERTAS,
        total_monitorados=len(PRODUTOS),
        alertas_enviados=47,
        economia_total=2840)

@app.route("/api/historico/<int:pid>")
def historico(pid):
    p = next((x for x in PRODUTOS if x["id"]==pid), None)
    if not p: return jsonify([])
    return jsonify(gerar_historico(p["preco_atual"]))

@app.route("/api/checar")
def checar():
    # Simula verificação de preços
    alertas = []
    for p in PRODUTOS:
        novo = round(p["preco_atual"] * random.uniform(0.88, 1.08), 2)
        if novo < p["preco_alvo"]:
            alertas.append({"produto":p["nome"],"preco":novo,"alvo":p["preco_alvo"]})
    return jsonify({"verificados":len(PRODUTOS),"alertas":alertas,"hora":datetime.now().strftime("%H:%M:%S")})

@app.route("/api/adicionar", methods=["POST"])
def adicionar():
    d = request.json
    return jsonify({"ok":True,"msg":f"Produto '{d.get('nome','')}' adicionado ao monitoramento!"})

if __name__ == "__main__":
    port = int(os.environ.get("PORT", 5004))
    app.run(host="0.0.0.0", port=port, debug=False)
