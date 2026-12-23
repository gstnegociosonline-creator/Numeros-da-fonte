// Página privada do Gustavo: listar pedidos, marcar ORADO, guardar resposta, apagar.
// Protegida por LIVRO_ADMIN_TOKEN (variável secreta no Cloudflare, fora do código).
import { json, clean, isAdmin, nameNumber } from "../../_livro.js";

export async function onRequestGet({ request, env }) {
  if (!isAdmin(request, env)) return json({ ok: false }, 401);
  const { results } = await env.DB.prepare(
    "SELECT id, nome, por_quem, area, pedido, publico, lang, orado, resposta, criado_em, tipo, contato, pagamento " +
    "FROM pedidos ORDER BY orado ASC, id DESC LIMIT 300"
  ).all();
  const pedidos = (results || []).map((p) => {
    const n = nameNumber(p.nome, p.lang === "es" ? "es" : "pt");
    return { ...p, numero: n.total, raiz: n.root };
  });
  return json({ ok: true, pedidos });
}

export async function onRequestPost({ request, env }) {
  if (!isAdmin(request, env)) return json({ ok: false }, 401);
  let data;
  try {
    data = await request.json();
  } catch {
    return json({ ok: false }, 400);
  }
  const id = parseInt(data.id, 10);
  if (!id) return json({ ok: false }, 400);

  if (data.acao === "orado") {
    await env.DB.prepare("UPDATE pedidos SET orado = ? WHERE id = ?")
      .bind(data.orado ? 1 : 0, id).run();
  } else if (data.acao === "resposta") {
    await env.DB.prepare("UPDATE pedidos SET resposta = ? WHERE id = ?")
      .bind(clean(data.resposta, 2000), id).run();
  } else if (data.acao === "pagamento") {
    const estado = ["aguardando", "pago", "isento", "nao_aplica"].includes(data.pagamento)
      ? data.pagamento : "aguardando";
    await env.DB.prepare("UPDATE pedidos SET pagamento = ? WHERE id = ?")
      .bind(estado, id).run();
  } else if (data.acao === "apagar") {
    await env.DB.prepare("DELETE FROM pedidos WHERE id = ?").bind(id).run();
  } else {
    return json({ ok: false }, 400);
  }
  return json({ ok: true });
}
