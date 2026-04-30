import requests
from http.server import BaseHTTPRequestHandler, HTTPServer
import urllib.parse
import json

# ================= CONFIG =================
URL = "https://xkidetawikjqfmqfkkca.supabase.co"
API_KEY = "eyJhbGciOiJIUzI1NiIsInR5cCI6IkpXVCJ9.eyJpc3MiOiJzdXBhYmFzZSIsInJlZiI6InhraWRldGF3aWtqcWZtcWZra2NhIiwicm9sZSI6ImFub24iLCJpYXQiOjE3Nzc0OTczNTgsImV4cCI6MjA5MzA3MzM1OH0.VBSJBw7TRRr_2oYi6p99hWBfEQO4RFrJ15kknVkMyqs"
ADMIN_SENHA = "1234"


# ================= SUPABASE =================
def salvar(Nome, Telefone, Aparelho, Problema):
    url = f"{URL}/rest/v1/pedidos"

    headers = {
        "apikey": API_KEY,
        "Authorization": f"Bearer {API_KEY}",
        "Content-Type": "application/json"
    }

    data = {
        "Nome": Nome,
        "Telefone": Telefone,
        "Aparelho": Aparelho,
        "Problema": Problema,
        "Status": "Pendente"
    }

    requests.post(url, json=data, headers=headers)


def get_pedidos():
    url = f"{URL}/rest/v1/pedidos?select=*"
    headers = {
        "apikey": API_KEY,
        "Authorization": f"Bearer {API_KEY}"
    }
    return requests.get(url, headers=headers).json()


# ================= HTML =================
def layout(content):
    return f"""
<!DOCTYPE html>
<html>
<head>
<meta charset="UTF-8">
<title>Assistência Técnica Premium</title>

<style>
body {{
    margin:0;
    font-family:Arial;
    background:#0b1220;
    color:#e5e7eb;
}}

.header {{
    background:#0f172a;
    padding:20px;
    text-align:center;
    border-bottom:1px solid #1f2937;
}}

.container {{
    max-width:650px;
    margin:30px auto;
    background:#111827;
    padding:20px;
    border-radius:14px;
    box-shadow:0 10px 30px rgba(0,0,0,0.4);
}}

.card {{
    background:#0b1220;
    border:1px solid #1f2937;
    padding:14px;
    margin:12px 0;
    border-radius:12px;
}}

input, textarea, select {{
    width:100%;
    padding:12px;
    margin:8px 0;
    border-radius:10px;
    border:1px solid #1f2937;
    background:#0b1220;
    color:white;
}}

button {{
    width:100%;
    padding:12px;
    border:none;
    border-radius:10px;
    background:#2563eb;
    color:white;
    font-weight:bold;
}}

.whats {{
    background:#25D366;
}}

img {{
    border-radius:10px;
}}
</style>

</head>
<body>

<div class="header">
🔧 Assistência Técnica Oficial<br>
<small>Micro-ondas • Geladeira • Fogão • Ventilador</small>
</div>

{content}

</body>
</html>
"""


# ================= SERVER =================
class Server(BaseHTTPRequestHandler):

    def do_GET(self):

        # ---------- ADMIN ----------
        if self.path == "/admin":
            self.send(layout("""
            <div class="container">
            <h2>🔐 Login Admin</h2>
            <form method="POST" action="/login">
            <input name="senha" placeholder="Senha">
            <button>Entrar</button>
            </form>
            </div>
            """))
            return

        # ---------- PAINEL ----------
        if self.path == "/painel":
            pedidos = get_pedidos()
            pedidos_json = json.dumps(pedidos)

            html = f"""
<div class='container'>
<h2>📊 Central de Chamados</h2>

<div class="card">
<h3>📈 Dashboard</h3>
<canvas id="grafico"></canvas>
</div>
"""

            for p in pedidos:
                html += f"""
                <div class="card">
                    <b>{p.get('Nome','')}</b><br><br>

                    📞 {p.get('Telefone','')}<br>
                    📱 {p.get('Aparelho','')}<br>
                    ⚠️ {p.get('Problema','')}<br>
                    📌 {p.get('Status','Pendente')}<br><br>

                    <a href="https://wa.me/{p.get('Telefone','')}" target="_blank">
                        <button class="whats">📲 WhatsApp</button>
                    </a>
                </div>
                """

            html += f"""
</div>

<script src="https://cdn.jsdelivr.net/npm/chart.js"></script>

<script>
const pedidos = {pedidos_json};

const dados = {{
    "Micro-ondas": 0,
    "Geladeira": 0,
    "Fogão": 0,
    "Ventilador": 0
}};

pedidos.forEach(p => {{
    const a = (p.Aparelho || "").trim();
    if (dados[a] !== undefined) {{
        dados[a]++;
    }}
}});

new Chart(document.getElementById('grafico'), {{
    type: 'bar',
    data: {{
        labels: Object.keys(dados),
        datasets: [{{
            label: 'Chamados',
            data: Object.values(dados),
            backgroundColor: '#2563eb'
        }}]
    }}
}});
</script>
"""

            self.send(layout(html))
            return

        # ---------- HOME (TUDO MELHORADO) ----------
        self.send(layout("""
<div class="container">

<div class="card" style="text-align:center;">
<h2>🔧 Assistência Técnica Profissional</h2>
<p>Conserto rápido de eletrodomésticos com qualidade e confiança</p>
</div>

<div class="card">
<h3>⭐ Por que escolher a gente?</h3>
<p>✔ Atendimento rápido</p>
<p>✔ Técnicos especializados</p>
<p>✔ Orçamento sem compromisso</p>
<p>✔ Suporte via WhatsApp</p>
</div>

<div class="card">
<h3>🔩 Serviços</h3>

<div style="display:grid;grid-template-columns:1fr 1fr;gap:10px;text-align:center;">

<div>
<img src="https://i.imgur.com/7kQEsHU.png" width="100%">
<p>Micro-ondas</p>
</div>

<div>
<img src="https://i.imgur.com/8QJZb7y.png" width="100%">
<p>Geladeira</p>
</div>

<div>
<img src="https://i.imgur.com/5vQZ5dR.png" width="100%">
<p>Fogão</p>
</div>

<div>
<img src="https://i.imgur.com/2mKZ2sS.png" width="100%">
<p>Ventilador</p>
</div>

</div>
</div>

<div class="card" style="text-align:center;">
<h3>📞 Atendimento rápido</h3>
<a href="https://wa.me/5581982393467">
<button class="whats">💬 Chamar no WhatsApp</button>
</a>
</div>

<div class="card">
<h2>📩 Abrir Chamado</h2>

<form method="POST">

<input name="Nome" placeholder="Nome completo" required>

<input name="Telefone" placeholder="Telefone com DDD" required>

<select name="Aparelho" required>
<option value="">Selecione</option>
<option>Micro-ondas</option>
<option>Geladeira</option>
<option>Fogão</option>
<option>Ventilador</option>
</select>

<textarea name="Problema" placeholder="Descreva o problema" required></textarea>

<button>Enviar solicitação</button>

</form>

</div>

</div>
"""))


    def do_POST(self):

        if self.path == "/login":
            size = int(self.headers['Content-Length'])
            data = self.rfile.read(size).decode()
            form = urllib.parse.parse_qs(data)

            if form.get("senha",[""])[0] == ADMIN_SENHA:
                self.send_response(302)
                self.send_header("Location","/painel")
                self.end_headers()
            else:
                self.send(layout("<h2>Senha incorreta</h2>"))
            return

        size = int(self.headers['Content-Length'])
        data = self.rfile.read(size).decode()
        form = urllib.parse.parse_qs(data)

        salvar(
            form.get("Nome",[""])[0],
            form.get("Telefone",[""])[0],
            form.get("Aparelho",[""])[0],
            form.get("Problema",[""])[0]
        )

        self.send(layout("""
        <div class="container">
        <h2>✔ Pedido enviado</h2>
        <p>Entraremos em contato em breve.</p>
        </div>
        """))


    def send(self, html):
        self.send_response(200)
        self.send_header("Content-type","text/html; charset=utf-8")
        self.end_headers()
        self.wfile.write(html.encode())


server = HTTPServer(('0.0.0.0',8080), Server)
print("🔥 Sistema completo rodando")
server.serve_forever()
