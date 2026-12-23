// POST /api/livro — recebe um nome no Livro de Orações.
import { json, clean, ipHash } from "../_livro.js";

const AREAS = ["familia", "saude", "trabalho", "paz", "protecao", "outro"];
const LANGS = ["pt", "es", "en"];

export async function onRequestPost({ request, env }) {
  let data;
  try {
    data = await request.json();
  } catch {
    return json({ ok: false, erro: "formato" }, 400);
  }
  // Campo-armadilha: robô preenche, pessoa não vê. Responde como se deu certo.
  if (clean(data.site, 50)) return json({ ok: true });

  const nome = clean(data.nome, 80);
  if (nome.length < 2) return json({ ok: false, erro: "nome" }, 400);
  const porQuem = clean(data.por_quem, 80);
  const area = AREAS.includes(data.area) ? data.area : "";
  const pedido = clean(data.pedido, 600);
  const publico = data.publico ? 1 : 0;
  const lang = LANGS.includes(data.lang) ? data.lang : "pt";
  const tipo = data.tipo === "pessoal" ? "pessoal" : "comunidade";
  const contato = tipo === "pessoal" ? clean(data.contato, 120) : "";
  const pagamento = tipo === "pessoal" ? "aguardando" : "nao_aplica";

  const hash = await ipHash(request);
  if (hash) {
    const recent = await env.DB.prepare(
      "SELECT COUNT(*) AS c FROM pedidos WHERE ip_hash = ? AND criado_em > datetime('now','-1 hour')"
    ).bind(hash).first();
    if (recent && recent.c >= 8) return json({ ok: false, erro: "devagar" }, 429);
  }

  await env.DB.prepare(
    "INSERT INTO pedidos (nome, por_quem, area, pedido, publico, lang, ip_hash, tipo, contato, pagamento) VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, ?)"
  ).bind(nome, porQuem, area, pedido, publico, lang, hash, tipo, contato, pagamento).run();

  return json({ ok: true });
}
