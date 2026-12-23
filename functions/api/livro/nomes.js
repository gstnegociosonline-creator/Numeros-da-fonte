// GET /api/livro/nomes — só primeiros nomes de quem permitiu. Pedido nunca sai daqui.
import { json } from "../../_livro.js";

export async function onRequestGet({ env }) {
  const { results } = await env.DB.prepare(
    "SELECT nome FROM pedidos WHERE publico = 1 ORDER BY id DESC LIMIT 120"
  ).all();
  const seen = new Set();
  const nomes = [];
  for (const row of results || []) {
    const first = String(row.nome || "").trim().split(/\s+/)[0];
    if (!first) continue;
    const key = first.toLowerCase();
    if (seen.has(key)) continue;
    seen.add(key);
    nomes.push(first.slice(0, 30));
    if (nomes.length >= 60) break;
  }
  return json({ nomes });
}
