# Números da Fonte

A casa da consulta dos números da Fonte: o número que apareceu para você, as
horas iguais e o número do seu nome — em português e espanhol, leitura direta e
simples, com Conselho / Direção / Atenção e um passo concreto para hoje.

> A Fonte fala através de tudo. Escuta o que esse número veio te dizer.
> La Fuente habla a través de todo. Escucha lo que este número vino a decirte.

Site no ar: https://numeros-da-fonte.pages.dev
Comunidade: Jesús te responde — "Escribe tu nombre. Yo te respondo."

## Como funciona

- `generate.py` — gerador reproduzível (Python 3, sem dependências). Gera as
  **2.082 páginas** (1.041 PT + 1.041 ES) em `dist/`:
  números 0–999 (`/numero/111/`, `/es/numero/111/`), horas iguais e espelhadas
  (`/hora/11-11/`), índices, Meu nome/Mi nombre (calculadora no navegador),
  home com busca e abertura 369, sitemap dividido, robots, 404 acolhedora.
- `verify.py` — auditoria: sitemap × arquivos, links internos, frases
  repetidas entre páginas, frases proibidas, títulos únicos, calculadora.
- Cada página: title/description de busca, canonical, hreflang PT/ES, Open
  Graph/Twitter, JSON-LD, breadcrumb e links internos (vizinhos, raiz, espelho,
  horas, nome, 369). Sem anúncios. Favoritos/histórico ficam no aparelho.

```bash
python3 generate.py   # gera dist/
python3 verify.py     # audita (precisa de node p/ testar a calculadora)
```

## Publicar no Cloudflare Pages (ligado ao Git)

Build command: `python3 generate.py` · Build output directory: `dist`
Production branch: `main`. Cada push na `main` republica sozinho, sem upload
manual. A base canônica padrão já é `https://numeros-da-fonte.pages.dev`
(trocar com `BASE_URL=https://seudominio python3 generate.py` se um dia houver
domínio próprio).

## Google Search Console (passo seguinte)

Adicionar propriedade (prefixo do URL), verificar, enviar `sitemap.xml` e
acompanhar indexação e buscas que trazem gente. Sem promessa de posição.

## Regras da calculadora Meu nome

Cada som casa com a letra hebraica equivalente, valores tradicionais (álef א=1
até tav ת=400): vogais a=א(1), e=ה(5), i=י(10), o/u=ו(6); v=ב(2); j PT=ז(7),
j ES=ח(8); s entre vogais (PT)=ז(7), senão ס(60); c/g mudam pelo som antes de
e/i; ch=ש(300); lh=ל+י; nh=נ+י; ll (ES)=י; ç=ס; ñ=נ+י; h mudo não conta.
Conferido: **Gustavo = 478, raiz 1** · **Jesús (ES) = 139, raiz 4**.

Aqui ninguém promete milagre, cura, dinheiro ou data — só conselho, direção e
um passo de luz para hoje. Mente livre: a verdade não tem lado, ela revela o
oculto.
