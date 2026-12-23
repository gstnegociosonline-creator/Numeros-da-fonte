// Livro de Orações — helpers compartilhados das Functions.
// Dados mínimos, pedido nunca público, sem rastreamento.

export function json(data, status = 200) {
  return new Response(JSON.stringify(data), {
    status,
    headers: {
      "Content-Type": "application/json; charset=utf-8",
      "Cache-Control": "no-store",
      "X-Robots-Tag": "noindex",
    },
  });
}

export function clean(s, max) {
  return String(s == null ? "" : s).replace(/[\u0000-\u001f\u007f]/g, " ").trim().slice(0, max);
}

export async function ipHash(request) {
  const ip = request.headers.get("CF-Connecting-IP") || "";
  if (!ip) return "";
  const buf = await crypto.subtle.digest(
    "SHA-256",
    new TextEncoder().encode("livro-oracoes|" + ip)
  );
  return [...new Uint8Array(buf)].map((b) => b.toString(16).padStart(2, "0")).join("").slice(0, 32);
}

export function isAdmin(request, env) {
  const token = env.LIVRO_ADMIN_TOKEN || "";
  const given = request.headers.get("x-admin-token") || "";
  if (!token || given.length !== token.length) return false;
  let diff = 0;
  for (let i = 0; i < token.length; i++) diff |= token.charCodeAt(i) ^ given.charCodeAt(i);
  return diff === 0;
}

// Número do nome (mesma equivalência de letras hebraicas do site)
const HEB = { alef:1, bet:2, gimel:3, dalet:4, he:5, vav:6, zayin:7, het:8, tet:9, yod:10,
  kaf:20, lamed:30, mem:40, nun:50, samekh:60, ayin:70, pe:80, tsadi:90, qof:100,
  resh:200, shin:300, tav:400 };

export function nameNumber(name, lang) {
  const lower = String(name || "").trim().toLowerCase();
  const strip = (s) => s.normalize("NFD").replace(/[\u0300-\u036f]/g, "");
  const isVowel = (c) => !!c && "aeiouáéíóúàèìòùâêîôûãõäëïöü".indexOf(c) >= 0;
  let total = 0, i = 0;
  const add = (k) => { total += HEB[k]; };
  while (i < lower.length) {
    const c = lower[i], n = lower[i + 1] || "", pair = c + n;
    if (c === " " || c === "-" || c === "'") { i++; continue; }
    if (pair === "ch") { add("shin"); i += 2; continue; }
    if (lang === "pt" && pair === "lh") { add("lamed"); add("yod"); i += 2; continue; }
    if (lang === "pt" && pair === "nh") { add("nun"); add("yod"); i += 2; continue; }
    if (lang === "es" && pair === "ll") { add("yod"); i += 2; continue; }
    if (pair === "ss") { add("samekh"); i += 2; continue; }
    if (pair === "rr") { add("resh"); i += 2; continue; }
    if (c === "q" && n === "u" && "eiéí".indexOf(lower[i + 2] || "") >= 0) { add("kaf"); i += 2; continue; }
    const b = strip(c);
    if (c === "ç") add("samekh");
    else if (c === "ñ") { add("nun"); add("yod"); }
    else if (b === "a") add("alef");
    else if (b === "b") add("bet");
    else if (b === "c") add("eiéí".indexOf(n) >= 0 ? "samekh" : "kaf");
    else if (b === "d") add("dalet");
    else if (b === "e") add("he");
    else if (b === "f") add("pe");
    else if (b === "g") add("eiéí".indexOf(n) >= 0 ? (lang === "es" ? "het" : "zayin") : "gimel");
    else if (b === "h") { /* mudo */ }
    else if (b === "i") add("yod");
    else if (b === "j") add(lang === "es" ? "het" : "zayin");
    else if (b === "k") add("kaf");
    else if (b === "l") add("lamed");
    else if (b === "m") add("mem");
    else if (b === "n") add("nun");
    else if (b === "o" || b === "u") add("vav");
    else if (b === "p") add("pe");
    else if (b === "q") add("kaf");
    else if (b === "r") add("resh");
    else if (b === "s") add(lang === "pt" && isVowel(lower[i - 1] || "") && isVowel(n) ? "zayin" : "samekh");
    else if (b === "t") add("tav");
    else if (b === "v") add("bet");
    else if (b === "w") add("vav");
    else if (b === "x") add("shin");
    else if (b === "y") add("yod");
    else if (b === "z") add("zayin");
    i++;
  }
  let root = total;
  while (root > 9) root = String(root).split("").reduce((a, x) => a + +x, 0);
  return { total, root };
}
