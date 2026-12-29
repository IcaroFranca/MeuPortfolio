"""Poses do personagem na capa, com o esqueleto do repositório IcaroFranca/IcaroFranca (pasta animacao).
Uso: python pulo.py <pasta animacao do perfil> <saida.png> <saida.json> [folha de conferência.png]
O arco do pulo é feito pela página; aqui saem só as poses, a 25 quadros por segundo."""
import sys, json, math
sys.path.insert(0, sys.argv[1])
from PIL import Image, ImageDraw
from ator import Ator, desenha, SOLTA, PERNA
from heroi import Folha
seqs = {}
def fecha(nome, a, de=0, **m): a.firma_bracos(); seqs[nome] = (a.q[de:], m)

# espera: respira, muda o peso de lado, pisca duas vezes e olha para baixo. Dá para repetir sem emenda.
a = Ator(0, 0, 'F'); D, E = SOLTA['F']
a.atua(64, corpo=[(14, (0, 1)), (30, (0, 0)), (46, (0, 1)), (62, (0, 0))], cab=[(17, (0, 0)), (20, (1, 0)), (34, (1, 0)), (40, (0, 0)), (49, (-1, 0)), (58, (-1, 0)), (64, (0, 0))],
       maoD=[(16, (D[0] - 1, D[1])), (32, D), (48, (D[0] - 1, D[1])), (64, D)], maoE=[(18, (E[0] + 1, E[1])), (34, E), (50, (E[0] + 1, E[1])), (64, E)],
       olhos=[(9, 'meio'), (10, 'fecha'), (12, 'meio'), (13, 'aberto'), (24, 'baixo'), (34, 'aberto'), (50, 'meio'), (51, 'fecha'), (53, 'meio'), (54, 'aberto')], cracha=[(20, (0, 0)), (24, (1, 0)), (36, (0, 0)), (53, (-1, 0)), (62, (0, 0))])
fecha('espera', a)

def pulo(v):
    s = 1 if v == 'T' else -1; P, L = ('D', 'E') if s > 0 else ('E', 'D')           # braço de perto e de longe
    x = lambda *c: [(k[0], (s * k[1][0], k[1][1]), *k[2:]) for k in c]
    a = Ator(0, 0, 'F'); a.vira(v, 4); M = {}; perto, longe = 'mao' + P, 'mao' + L; p0 = a.p[perto]; l0 = a.p[longe]
    # antecipação: agacha para o lado contrário, braços vão para trás; segura um instante
    M['ante'] = len(a.q)
    a.atua(11, corpo=x((3, (0, -1), 'freia'), (9, (-1, 4), 'suave'), (11, (-1, 4))), alt=[(3, 1), (8, -2), (11, -2)], incl=[(3, 1), (9, 4), (11, 4)], cab=x((4, (0, 0)), (9, (1, 1)), (11, (1, 1))),
           **{perto: x((3, (-4, -8)), (9, (-14, -9), 'freia'), (11, (-14, -10))), longe: x((4, (8, -8)), (10, (-3, -6), 'freia'), (11, (-4, -7)))},
           olhos=[(2, 'baixo'), (9, 'aberto')], boca=[(3, 'serio')], cabelo=x((4, (0, 1)), (7, (0, -1)), (11, (0, 0))), cracha=x((5, (0, 0)), (9, (2, 0)), (11, (1, 0))))
    # impulso: estica inteiro, braços sobem, sai pela ponta dos pés
    M['ar'] = len(a.q) + 2
    a.atua(4, corpo=x((2, (1, -2), 'acelera'), (4, (1, -3))), alt=[(2, 2), (4, 3)], incl=[(2, 4), (4, 3)], cab=x((2, (0, 1)), (4, (0, 0))),
           **{perto: x((2, (3, -9), 'acelera'), (4, (9, -22))), longe: x((2, (11, -12), 'acelera'), (4, (17, -23)))},
           olhos=[(1, 'aberto')], boca=[(1, 'aberta')], cabelo=x((2, (0, 1)), (4, (-2, 1))), cracha=x((2, (0, 1)), (4, (-2, 1))), fD=[(1, 'ponta'), (3, 'ar')], fE=[(1, 'ponta'), (3, 'ar')], mD=[(3, 'aberta')], mE=[(3, 'aberta')])
    # no ar: recolhe as pernas, desacelera no alto, abre os braços para equilibrar
    a.atua(7, corpo=x((3, (0, -2)), (7, (0, -1))), alt=[(3, 0), (7, 0)], incl=[(4, 2), (7, 0)], **{perto: x((4, (-9, -21), 'suave', 2), (7, (-13, -18))), longe: x((5, (17, -21)), (7, (16, -18)))},
           olhos=[(2, 'feliz')], boca=[(2, 'sorriso')], cabelo=x((3, (-2, 1)), (7, (0, -1))), cracha=x((4, (-1, 0)), (7, (0, -1))), cab=x((4, (0, -1)), (7, (0, 0))))
    # queda: procura o chão com os pés, cabelo e crachá ficam para trás, no alto
    a.atua(5, corpo=x((3, (0, -2)), (5, (0, -2))), alt=[(3, 1), (5, 2)], incl=[(5, -1)], **{perto: x((5, (-13, -22))), longe: x((5, (15, -22)))},
           olhos=[(1, 'baixo')], boca=[(2, 'oh')], cabelo=x((2, (0, -1)), (5, (0, -1))), cracha=x((3, (0, -2)), (5, (0, -2))), cab=x((4, (0, 1))), fD=[(3, 'ponta')], fE=[(4, 'ponta')])
    M['chao'] = len(a.q)
    # pouso: amassa rápido, os braços chegam depois; sobe além do ponto e assenta, com a cabeça e o cabelo por último
    a.atua(19, corpo=x((2, (0, 4), 'freia'), (4, (0, 4)), (9, (0, -1)), (13, (0, 1)), (17, (0, 0))), alt=[(2, -2), (4, -2), (9, 1), (13, 0)], incl=[(2, 2), (5, 3), (10, -1), (15, 0)],
           **{perto: x((3, (-13, -11), 'freia'), (6, (-10, -5)), (11, (-8, -7)), (16, (s * p0[0], p0[1]))), longe: x((4, (14, -10), 'freia'), (7, (10, -4)), (12, (9, -8)), (18, (s * l0[0], l0[1])))},
           cab=x((2, (0, 0)), (4, (1, 2)), (8, (0, 0)), (11, (0, -1)), (15, (0, 0))), cabelo=x((2, (0, -1)), (4, (0, 1)), (7, (0, 1)), (10, (0, -1)), (14, (0, 1)), (18, (0, 0))), cracha=x((3, (0, 1)), (6, (2, 0)), (10, (-1, 0)), (14, (1, 0)), (18, (0, 0))),
           fD=[(1, 'chao')], fE=[(1, 'chao')], mD=[(5, 'punho')], mE=[(6, 'punho')], olhos=[(1, 'fecha'), (6, 'meio'), (8, 'aberto')], boca=[(1, 'serio'), (8, 'leve'), (10, 'sorriso')])
    a.p.update(boca='leve'); a.vira('F', 4)
    # pernas recolhidas no ar: um pé sobe antes do outro
    n0, n1 = M['ar'], M['chao']
    for k in range(n0, n1):
        u = (k - n0) / (n1 - n0); g = math.sin(math.pi * min(1, u * 1.15)) ; a.q[k]['alto'] = {P: round(6 * g), L: round(4 * math.sin(math.pi * min(1, max(0, u * 1.15 - .08))))}
    fecha('dir' if s > 0 else 'esq', a, **M)
pulo('T'); pulo('E')

# aceno: abaixa antes de subir o braço, balança com a cabeça e volta pelo mesmo arco
a = Ator(0, 0, 'F'); a.atua(4, corpo=[(4, (0, 1))], olhos=[(3, 'meio')]); a.p.update(olhos='feliz', boca='sorriso'); a.ergue_braco(7, corpo=[(4, (0, -1)), (7, (0, 0))]); a.acena(48); a.baixa_braco(8, olhos=[(3, 'aberto')], boca=[(5, 'leve')]); a.atua(8, cab=[(6, (0, 0))], corpo=[(4, (0, 1)), (8, (0, 0))])
fecha('aceno', a)

# caminhada numa linha reta: o ciclo tem 14 quadros e avança 28 pixels; cada quadro é assentado no chão pelo pé mais baixo
def passeio(v):
    a = Ator(0, 0, v); a.anda((168, 0) if v == 'T' else (0, 168), vmax=2); q = a.q; i = next(k for k, z in enumerate(q) if max(z['x'], z['y']) >= 56); return q[i:i + 14]
seqs['anda_dir'] = (passeio('T'), {}); seqs['anda_esq'] = (passeio('E'), {})

# tablet: olha a tela, toca três vezes e levanta os olhos
a = Ator(0, 0, 'T', prop=('tablet', 'E', -9, -5, 'corpo'), maoE=(13, -9), maoD=(-4, -9), olhos='baixo')
a.atua(70, maoD=[(8, (1, -14)), (11, (3, -11), 'acelera'), (15, (1, -15)), (22, (0, -14)), (25, (3, -10), 'acelera'), (29, (1, -15)), (38, (0, -13)), (41, (2, -11), 'acelera'), (47, (-4, -9)), (70, (-4, -9))],
       cab=[(11, (0, 1)), (15, (0, 0)), (25, (0, 1)), (29, (0, 0)), (46, (0, -1)), (54, (0, 0)), (70, (0, 0))], corpo=[(14, (0, 1)), (30, (0, 0)), (50, (0, 1)), (68, (0, 0))],
       olhos=[(18, 'fecha'), (20, 'baixo'), (44, 'aberto'), (48, 'feliz'), (60, 'meio'), (62, 'baixo')], boca=[(45, 'sorriso'), (61, 'leve')], cracha=[(16, (0, 1)), (32, (0, 0))])
fecha('tablet', a)

# lupa: aproxima do rosto, percorre de um lado ao outro e comemora o achado
a = Ator(0, 0, 'T', prop=('lupa', 'E', -6, -12, 'meio'), maoE=(11, -15), cotE=(3, 3), frente='E', olhos='meio', incl=2)
a.atua(76, incl=[(12, 3), (26, 3), (40, 0), (54, 0), (66, 2), (76, 2)], cab=[(14, (1, 1)), (28, (1, 1)), (42, (-1, 0)), (54, (-1, 0)), (68, (0, 0)), (76, (0, 0))], maoE=[(13, (12, -14)), (28, (12, -14)), (41, (10, -16)), (54, (10, -16)), (68, (11, -15)), (76, (11, -15))],
       corpo=[(13, (1, 1)), (28, (1, 1)), (42, (-1, 0)), (54, (-1, 0)), (68, (0, 0)), (76, (0, 0))], boca=[(20, 'oh'), (30, 'leve'), (44, 'sorriso'), (64, 'leve')], cracha=[(17, (1, 0)), (32, (0, 0)), (46, (-1, 0)), (60, (0, 0))])
fecha('lupa', a)

# festa: recolhe, abre os braços além do ponto e balança duas vezes
a = Ator(0, 0, 'F', boca='sorriso')
a.atua(64, maoD=[(5, (-6, -8)), (13, (-14, -22), 'freia'), (16, (-13, -20)), (24, (-14, -22)), (32, (-13, -20)), (40, (-14, -22)), (46, (-13, -20)), (58, SOLTA['F'][0])], maoE=[(5, (7, -8)), (12, (16, -23), 'freia'), (15, (15, -21)), (24, (16, -23)), (32, (15, -21)), (40, (16, -23)), (46, (15, -21)), (60, SOLTA['F'][1])],
       corpo=[(5, (0, 3)), (10, (0, -2), 'freia'), (16, (0, 1)), (24, (0, -1)), (32, (0, 1)), (40, (0, -1)), (48, (0, 1)), (56, (0, 0))], alt=[(5, -2), (10, 2), (16, 0), (24, 1), (32, 0), (40, 1), (48, 0)], cab=[(8, (0, 1)), (14, (0, -1)), (20, (0, 0)), (28, (1, 0)), (44, (-1, 0)), (56, (0, 0))],
       cabelo=[(6, (0, -1)), (11, (0, 1)), (17, (0, -1)), (24, (0, 0))], mD=[(6, 'aberta'), (52, 'punho')], mE=[(6, 'aberta'), (54, 'punho')], olhos=[(4, 'fecha'), (7, 'feliz'), (54, 'meio'), (56, 'aberto')], boca=[(6, 'aberta'), (20, 'sorriso'), (58, 'leve')])
a.atua(30, corpo=[(14, (0, 1)), (30, (0, 0))], olhos=[(12, 'fecha'), (15, 'aberto')]); fecha('festa', a)

# queda: corpo esticado, braços e pernas batendo em tempos trocados, cabelo e crachá para cima. Repete sem emenda a cada 16 quadros
a = Ator(0, 0, 'F', corpo=(0, -2), alt=1, olhos='feliz', boca='aberta', cabelo=(0, -1), cracha=(0, -2), mD='aberta', mE='aberta', fD='ar', fE='ar', maoD=(-14, -20), maoE=(14, -24))
a.atua(16, maoD=[(4, (-12, -24)), (8, (-14, -20)), (12, (-12, -24)), (16, (-14, -20))], maoE=[(4, (15, -20)), (8, (14, -24)), (12, (15, -20)), (16, (14, -24))],
       corpo=[(4, (0, -3)), (8, (0, -2)), (12, (0, -3)), (16, (0, -2))], alt=[(8, 2), (16, 1)], cab=[(4, (1, 0)), (8, (0, 1)), (12, (-1, 0)), (16, (0, 0))], cracha=[(4, (1, -2)), (8, (0, -1)), (12, (-1, -2)), (16, (0, -2))])
for k, z in enumerate(a.q): u = 2 * math.pi * k / 16; z['alto'] = dict(D=round(3 + 3 * math.sin(u * 2)), E=round(3 - 3 * math.sin(u * 2)))
fecha('cai', a)

# voo: punho para o alto, outro braço junto do corpo, pernas juntas para trás, cabelo achatado pelo vento
a = Ator(0, 0, 'T', corpo=(1, -3), alt=3, incl=4, olhos='aberto', boca='sorriso', cabelo=(-1, 1), cracha=(-2, 1), fD='ponta', fE='ponta', maoD=(-9, -8), maoE=(23, -29), cotE=(1, 1), frente='E')
a.atua(16, maoE=[(4, (24, -29)), (8, (23, -30)), (12, (23, -29)), (16, (23, -29))], maoD=[(8, (-10, -9)), (16, (-9, -8))], corpo=[(5, (1, -2)), (10, (1, -3)), (16, (1, -3))], cab=[(6, (0, -1)), (12, (0, 0))],
       cracha=[(3, (-3, 1)), (6, (-2, 0)), (10, (-3, 1)), (16, (-2, 1))], cabelo=[(5, (-2, 1)), (10, (-1, 1)), (16, (-1, 1))], olhos=[(16, 'aberto')])
for k, z in enumerate(a.q): z['pes'] = dict(D=(-5, 2), E=(-5, -1)); z['alto'] = dict(D=k // 4 % 2, E=1 - k // 4 % 2)
fecha('voa', a)

# a mesma queda de três quartos, para quando ele vai pousar já de lado (tablet e lupa)
a = Ator(0, 0, 'T', corpo=(0, -2), alt=1, olhos='feliz', boca='aberta', cabelo=(0, -1), cracha=(0, -2), mD='aberta', mE='aberta', fD='ar', fE='ar', maoD=(-13, -19), maoE=(15, -23))
a.atua(16, maoD=[(4, (-12, -23)), (8, (-13, -19)), (12, (-12, -23)), (16, (-13, -19))], maoE=[(4, (17, -19)), (8, (15, -23)), (12, (17, -19)), (16, (15, -23))],
       corpo=[(4, (0, -3)), (8, (0, -2)), (12, (0, -3)), (16, (0, -2))], alt=[(8, 2), (16, 1)], cab=[(4, (1, 0)), (8, (0, 1)), (12, (0, 0)), (16, (0, 0))], cracha=[(4, (1, -2)), (8, (0, -1)), (12, (-1, -2)), (16, (0, -2))])
for k, z in enumerate(a.q): u = 2 * math.pi * k / 16; z['alto'] = dict(D=round(3 + 3 * math.sin(u * 2)), E=round(3 - 3 * math.sin(u * 2)))
fecha('cai_t', a)

# pouso de frente e de três quartos: amassa, passa do ponto e assenta, sem virar o corpo
def pouso(v):
    D, E = SOLTA[v]; a = Ator(0, 0, v, corpo=(0, -2), alt=2, olhos='baixo', boca='oh', cabelo=(0, -1), cracha=(0, -2), maoD=(-13, -22), maoE=(15, -22), mD='aberta', mE='aberta')
    a.atua(18, corpo=[(2, (0, 4), 'freia'), (4, (0, 4)), (9, (0, -1)), (13, (0, 1)), (17, (0, 0))], alt=[(2, -2), (4, -2), (9, 1), (13, 0)], maoD=[(3, (-14, -11), 'freia'), (6, (-11, -5)), (11, (D[0] - 1, D[1] - 2)), (16, D)], maoE=[(4, (15, -10), 'freia'), (7, (12, -4)), (12, (E[0] + 1, E[1] - 2)), (18, E)],
           cab=[(4, (0, 2)), (8, (0, 0)), (11, (0, -1)), (15, (0, 0))], cabelo=[(2, (0, -1)), (4, (0, 1)), (10, (0, -1)), (14, (0, 1)), (18, (0, 0))], cracha=[(3, (0, 1)), (6, (1, 0)), (10, (-1, 0)), (16, (0, 0))],
           mD=[(5, 'punho')], mE=[(6, 'punho')], olhos=[(1, 'fecha'), (6, 'meio'), (8, 'aberto')], boca=[(1, 'serio'), (8, 'sorriso'), (16, 'leve')])
    fecha('pousa' if v == 'F' else 'pousa_t', a)
pouso('F'); pouso('T')

im = {}; ordem = []; mapa = {}; caixa = None
for nome, (q, m) in seqs.items():
    ids = []
    for k in q:
        c, s, *_ = desenha(k); f = Image.new('RGBA', c.size); f.alpha_composite(c); s and f.alpha_composite(s); 
        if nome.startswith('anda'): fundo = f.getbbox()[3]; g = Image.new('RGBA', f.size); g.paste(f, (0, Folha.CY + PERNA + 1 - fundo)); f = g
        b = f.tobytes()
        if b not in im: im[b] = len(ordem); ordem.append(f); bb = f.getbbox(); caixa = bb if caixa is None else (min(caixa[0], bb[0]), min(caixa[1], bb[1]), max(caixa[2], bb[2]), max(caixa[3], bb[3]))
        ids.append(im[b])
    mapa[nome] = dict(q=ids, **m)
w, h = caixa[2] - caixa[0], caixa[3] - caixa[1]; col = 20; S = Image.new('RGBA', (w * col, h * -(-len(ordem) // col)))
for n, f in enumerate(ordem): S.paste(f.crop(caixa), (n % col * w, n // col * h))
S.quantize(64, method=Image.Quantize.FASTOCTREE).save(sys.argv[2], optimize=True)
json.dump(dict(w=w, h=h, col=col, x=Folha.CX - caixa[0], y=Folha.CY + PERNA - caixa[1], **mapa), open(sys.argv[3], 'w'), separators=(',', ':')); print(len(ordem), 'desenhos', w, h, {k: (len(v['q']), {a: b for a, b in v.items() if a != 'q'}) for k, v in mapa.items()})
if len(sys.argv) > 4:
    def tira(nome): return [ordem[i].crop(caixa) for i in mapa[nome]['q']]
    L = [tira('cai_t'), tira('pousa'), tira('pousa_t')]; F = Image.new('RGB', (w * 14, h * 12), '#20242c'); y = 0
    for t in L:
        for k, f in enumerate(t): F.paste(f, (k % 14 * w, y + k // 14 * h), f)
        y += -(-len(t) // 14) * h
    F.crop((0, 0, w * 14, y)).resize((w * 28, y * 2), 0).save(sys.argv[4])
