"""
Diagrama 7 - Diagrama de Casos de Uso
Atores: Cliente, Administrador
Sem bibliotecas externas - gera SVG
"""

def ator(svg, cx, cy, nome):
    # Cabeça
    svg.append(f'<circle cx="{cx}" cy="{cy-52}" r="16" fill="white" stroke="#333" stroke-width="1.5"/>')
    # Corpo
    svg.append(f'<line x1="{cx}" y1="{cy-36}" x2="{cx}" y2="{cy}" stroke="#333" stroke-width="1.5"/>')
    # Braços
    svg.append(f'<line x1="{cx-22}" y1="{cy-22}" x2="{cx+22}" y2="{cy-22}" stroke="#333" stroke-width="1.5"/>')
    # Pernas
    svg.append(f'<line x1="{cx}" y1="{cy}" x2="{cx-18}" y2="{cy+28}" stroke="#333" stroke-width="1.5"/>')
    svg.append(f'<line x1="{cx}" y1="{cy}" x2="{cx+18}" y2="{cy+28}" stroke="#333" stroke-width="1.5"/>')
    # Nome
    svg.append(f'<text x="{cx}" y="{cy+50}" text-anchor="middle" font-family="Arial" '
               f'font-size="13" font-weight="bold" fill="#333">{nome}</text>')

def caso(svg, cx, cy, txt, w=190, h=50):
    svg.append(f'<ellipse cx="{cx}" cy="{cy}" rx="{w//2}" ry="{h//2}" '
               f'fill="white" stroke="#333" stroke-width="1.2"/>')
    linhas = txt.split("\n")
    dy = -(len(linhas)-1)*9
    for l in linhas:
        svg.append(f'<text x="{cx}" y="{cy+dy+5}" text-anchor="middle" '
                   f'font-family="Arial" font-size="11" fill="#333">{l}</text>')
        dy += 18

def linha(svg, x1, y1, x2, y2, dash=False, cor="#555"):
    d = ' stroke-dasharray="6,4"' if dash else ""
    svg.append(f'<line x1="{x1}" y1="{y1}" x2="{x2}" y2="{y2}" stroke="{cor}" stroke-width="1.2"{d} '
               f'marker-end="url(#arr)"/>')

def gerar():
    W, H = 850, 620

    svg = []
    svg.append(f'<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{H}" style="background:#f0f4f8;">')
    svg.append('''<defs>
  <marker id="arr" markerWidth="10" markerHeight="7" refX="9" refY="3.5" orient="auto">
    <polygon points="0 0,10 3.5,0 7" fill="#555"/>
  </marker>
</defs>''')

    # Fronteira do sistema
    svg.append('<rect x="100" y="30" width="640" height="550" rx="8" '
               'fill="#FAFBFF" stroke="#555" stroke-width="2"/>')
    svg.append('<text x="420" y="25" text-anchor="middle" font-family="Arial" '
               'font-size="14" font-weight="bold" fill="#4A90D9">Diagrama de Uso</text>')

    # Ator Cliente
    ator(svg, 45, 340, "Cliente")

    # Ator Administrador
    ator(svg, 805, 500, "Administrador")

    # Casos de uso – lado esquerdo (Cliente)
    casos_cliente = [
        (300, 120, "Cliente acessa o\nsistema"),
        (300, 200, "Realiza o login"),
        (300, 290, "Visualiza os produtos"),
        (300, 375, "Adiciona ao carrinho"),
    ]
    for cx, cy, txt in casos_cliente:
        caso(svg, cx, cy, txt)
        linha(svg, 68, 310, cx-95, cy)

    # Casos de uso – lado direito
    casos_direito = [
        (580, 120, "Finaliza a compra"),
        (580, 210, "Sistema processa\npagamento"),
        (580, 300, "Pedido é confirmado"),
    ]
    for cx, cy, txt in casos_direito:
        caso(svg, cx, cy, txt)

    # Admin cases
    casos_admin = [
        (580, 430, "Gerenciar produtos"),
        (580, 510, "Gerenciar pedidos"),
    ]
    for cx, cy, txt in casos_admin:
        caso(svg, cx, cy, txt)
        linha(svg, 782, 480, cx+95, cy)

    # <<include>> de "Realiza o login" para "Sistema processa pagamento"
    linha(svg, 395, 200, 485, 210, dash=True)
    svg.append('<text x="440" y="196" text-anchor="middle" font-family="Arial" '
               'font-size="9" fill="#888">&lt;&lt;include&gt;&gt;</text>')

    svg.append(f'<text x="{W//2}" y="{H-5}" text-anchor="middle" font-family="Arial" '
               f'font-size="13" font-weight="bold" fill="#333">Diagrama de Casos de Uso</text>')
    svg.append('</svg>')

    with open("/mnt/user-data/outputs/diagrama7_usecase.svg", "w") as f:
        f.write("\n".join(svg))
    print("Diagrama 7 salvo!")

gerar()