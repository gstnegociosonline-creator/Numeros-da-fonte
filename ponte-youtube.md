# Ponte YouTube ⇄ Números da Fonte

Textos prontos para a curadoria do Gustavo. Nada foi alterado no canal.

## Na descrição de cada vídeo (ES, colar no fim)

```
Escribe tu nombre. Yo te respondo. 🤲
¿Un número te está llamando? Mira su significado aquí: https://numeros-da-fonte.pages.dev/es/
Y descubre el número de tu nombre: https://numeros-da-fonte.pages.dev/es/mi-nombre/
```

## Comentário do canal (ES, um por vídeo, junto do CTA)

Quando o CTA do vídeo for o nome, este comentário pode ser o próprio comentário do canal:

```
Escribe aquí tu nombre. Yo te respondo. 🤲
Y si un número te apareció hoy, mira lo que vino a decirte: https://numeros-da-fonte.pages.dev/es/
```

Nos outros vídeos, manter o CTA do vídeo e acrescentar só a segunda linha no fim do comentário do canal.

## Aba "Sobre" do canal (ES)

```
Jesús te responde. Aquí nadie es un número más: te respondemos por tu nombre.
Escribe tu nombre en los comentarios. Yo te respondo.
¿Un número te está llamando? Consulta su significado y el número de tu nombre:
https://numeros-da-fonte.pages.dev/es/
```

## Links do canal (personalização → links)

- Título: `Números de la Fuente`
- URL: `https://numeros-da-fonte.pages.dev/es/`

## Como a ponte funciona

- **YouTube → site:** descrição, comentário do canal e aba Sobre levam para a consulta do número e do nome. Quem chega pelo nome já entra no ritual.
- **Site → YouTube:** toda página do site tem, no rodapé, o candelabro e o convite "Escribe tu nombre, yo te respondo" ligando para o canal; a home e o Meu nome têm o card do ritual.
- Sem promessa de milagre, cura, dinheiro ou data em nenhum dos dois lados. É convite, não funil de venda.

## Search Console — passo que falta (com Gustavo, pelo navegador)

Conta: gst.negociosonline@gmail.com

1. Abrir https://search.google.com/search-console e entrar com a conta gst.negociosonline@gmail.com.
2. Adicionar propriedade → **Prefixo do URL** → `https://numeros-da-fonte.pages.dev/`
3. Verificação: escolher **tag HTML** — o Google mostra uma meta `google-site-verification` com um código. Esse código vai no `<head>` do site (me passar o código que eu coloco no generate.py e publico pelo GitHub), depois clicar **Verificar**.
   - Alternativa sem código: verificação por **Google Analytics/Tag Manager** não se aplica; **arquivo HTML** também serve (o Google dá um arquivo .html para subir na raiz — também consigo publicar pelo repo).
4. Depois de verificado: **Sitemaps** → enviar `sitemap.xml` (URL completa: `https://numeros-da-fonte.pages.dev/sitemap.xml`).
5. **Inspeção de URL** nas páginas principais (home, /es/, /numero/111/, /hora/11-11/, /meu-nome/, /es/mi-nombre/) → **Solicitar indexação**, uma por uma.
6. Nos dias seguintes, olhar **Desempenho → Consultas** para ver por quais buscas as pessoas chegam ("significado del número...", "hora espejo...") e ajustar títulos conforme o que aparecer de verdade.
