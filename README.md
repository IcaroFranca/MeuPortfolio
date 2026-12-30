# Portfólio · Ícaro Ferreira França

Meu site de portfólio. A página é um quadro de processos: cartões ligados por um fio, com as cores dos sistemas que desenvolvo na Flexibase, e um personagem em pixel art que aparece em algumas seções.

## O que tem no site

- **Capa:** um pedido fictício passa sozinho por SGC, Portal de Chamados, SGQ e Financeiro.
- **Sistemas:** demonstrações de cinco sistemas, com três telas cada. Os dados são fictícios.
- **Resultados:** três problemas contados como situação, tarefa, ação e resultado.
- **Stack:** 24 tecnologias, com filtro por sistema.
- **Trajetória, contribuições de 2026, certificados e outros projetos.**
- **Tema claro e escuro:** segue o sistema da pessoa e lembra a escolha.

## Como foi feito

HTML, CSS e JavaScript, sem framework e sem etapa de build.

| Pasta | Conteúdo |
|---|---|
| `index.html` | O site inteiro |
| `img/` | Imagens, certificados e desenhos do personagem |
| `animacao/pulo.py` | Gera as poses do personagem, com o esqueleto do [meu perfil](https://github.com/IcaroFranca/IcaroFranca/tree/main/animacao) |
| `curriculo/` | Currículo em HTML e o script que gera o PDF |
| `marca/` | A marca ÍF |

## Rodar localmente

```bash
python -m http.server 4871
```

Depois, abra http://localhost:4871.

## Gerar o currículo de novo

```bash
bash curriculo/gerar.sh
```
