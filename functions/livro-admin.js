// GET /livro-admin/ — página privada do livro (só a casca; os dados pedem o token).
const HTML = `<!DOCTYPE html>
<html lang="pt-BR"><head><meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1">
<meta name="robots" content="noindex,nofollow">
<meta name="color-scheme" content="light dark">
<title>Livro de Orações — página do Gustavo</title>
<link rel="stylesheet" href="/assets/style.css">
<style>
main{max-width:760px}
.pedido{text-align:left}
.pedido h3{margin:.1em 0 .3em;font-size:1.2rem;color:var(--ink)}
.pedido .meta{color:var(--muted);font-size:.92rem;line-height:1.6}
.pedido .texto{margin:.6em 0;line-height:1.7}
.selo{display:inline-block;padding:3px 12px;border-radius:999px;font-size:.85rem;font-weight:700;letter-spacing:.06em}
.selo.orado{background:var(--gold-pale);color:var(--gold-deep);border:1.5px solid var(--gold-soft)}
.selo.espera{background:var(--track);color:var(--muted);border:1.5px solid var(--line)}
.acoes{display:flex;flex-wrap:wrap;gap:9px;margin-top:14px}
.acoes button{min-height:48px;padding:10px 20px;border-radius:999px;cursor:pointer;font-size:.97rem;font-weight:600}
.btn-orado{background:linear-gradient(135deg,var(--btn1),var(--btn2));color:var(--btn-ink);border:0}
.btn-ghost{background:var(--surface);color:var(--ink);border:1.5px solid var(--line)}
.btn-apagar{background:transparent;color:#b04a3a;border:1.5px solid var(--line)}
.pedido textarea{margin-top:12px}
#token-card label{text-align:left}
.resumo{text-align:center;color:var(--muted)}
</style></head><body>
<header class="site"><a class="logo" href="/">Números <span class="gold">da Fonte</span></a></header>
<main>
<div class="hero"><h1 style="white-space:normal">Livro de Orações</h1>
<p class="tag">Página privada — os nomes que chegaram, para orar e responder pelo nome.</p></div>
<section class="card" id="token-card">
<label for="token">Chave de acesso</label>
<input type="text" id="token" autocomplete="off" placeholder="Cola a chave aqui">
<button type="submit" id="entrar" style="width:100%;margin-top:12px;min-height:52px;border:0;border-radius:14px;cursor:pointer;background:linear-gradient(135deg,var(--btn1),var(--btn2));color:var(--btn-ink);font-size:1.02rem;font-weight:600">Abrir o livro</button>
<p class="priv" id="token-erro"></p>
</section>
<p class="resumo" id="resumo"></p>
<div id="lista"></div>
</main>
<script>
var AREAS={familia:'Família',saude:'Saúde',trabalho:'Trabalho e dinheiro',paz:'Paz no coração',protecao:'Proteção',outro:'Outro'};
function esc(s){return String(s==null?'':s).replace(/&/g,'&amp;').replace(/</g,'&lt;').replace(/>/g,'&gt;').replace(/"/g,'&quot;');}
function first(s){return String(s||'').trim().split(/\\s+/)[0]||'';}
function token(){return sessionStorage.getItem('livro-token')||'';}
function api(method,body){
  return fetch('/api/livro/admin',{method:method,headers:{'Content-Type':'application/json','x-admin-token':token()},
    body:body?JSON.stringify(body):undefined}).then(function(r){
      if(r.status===401)throw new Error('401'); return r.json();});
}
function rascunho(p){
  var n=first(p.nome), quem=p.por_quem?first(p.por_quem):'';
  if(p.lang==='es'){
    return n+', tu nombre está guardado en nuestro libro y estamos orando por ti'+(quem?' y por '+quem:'')+
      '. El número de tu nombre es '+p.numero+' (raíz '+p.raiz+'). Como la Fuente me sirve, yo te sirvo. '+
      'Escribe tu nombre, yo te respondo: https://numeros-da-fonte.pages.dev/es/libro/';
  }
  if(p.lang==='en'){
    return n+', your name is kept in our book and we are praying for you'+(quem?' and for '+quem:'')+
      '. The number of your name is '+p.numero+' (root '+p.raiz+'). As the Source serves me, I serve you. '+
      'Write your name, I answer you: https://numeros-da-fonte.pages.dev/en/prayer-book/';
  }
  return n+', teu nome está guardado no nosso livro e estamos orando por ti'+(quem?' e por '+quem:'')+
    '. O número do teu nome é '+p.numero+' (raiz '+p.raiz+'). Como a Fonte me serve, eu te sirvo. '+
    'Escreve teu nome, eu te respondo: https://numeros-da-fonte.pages.dev/livro/';
}
function render(pedidos){
  var espera=pedidos.filter(function(p){return !p.orado;}).length;
  document.getElementById('resumo').textContent=pedidos.length?
    pedidos.length+' nome(s) no livro · '+espera+' esperando oração':'O livro ainda está vazio. O primeiro nome está a caminho.';
  document.getElementById('lista').innerHTML=pedidos.map(function(p){
    var meta=[p.criado_em+' (UTC)',p.lang.toUpperCase(),AREAS[p.area]||'',p.publico?'primeiro nome público permitido':'privado',
      'número '+p.numero+' · raiz '+p.raiz,
      p.tipo==='pessoal'?'PEDIDO PESSOAL · pagamento: '+(p.pagamento||'aguardando'):'comunidade (gratuito)'].filter(Boolean).join(' · ');
    return '<section class="card pedido" data-id="'+p.id+'">'
      +'<h3>'+esc(p.nome)+' <span class="selo '+(p.orado?'orado':'espera')+'">'+(p.orado?'ORADO':'ESPERANDO')+'</span></h3>'
      +'<p class="meta">'+esc(meta)+'</p>'
      +(p.por_quem?'<p class="texto"><strong>Por:</strong> '+esc(p.por_quem)+'</p>':'')
      +(p.tipo==='pessoal'&&p.contato?'<p class="texto"><strong>Contato:</strong> '+esc(p.contato)+'</p>':'')
      +(p.pedido?'<p class="texto">'+esc(p.pedido)+'</p>':'')
      +'<label class="flabel">Resposta pelo nome (rascunho editável)</label>'
      +'<textarea rows="3" class="resp">'+esc(p.resposta||rascunho(p))+'</textarea>'
      +'<div class="acoes">'
      +'<button class="btn-orado" data-acao="orado">'+(p.orado?'Desmarcar ORADO':'Marcar ORADO')+'</button>'
      +'<button class="btn-ghost" data-acao="copiar">Copiar resposta</button>'
      +'<button class="btn-ghost" data-acao="salvar">Guardar resposta</button>'
      +(p.tipo==='pessoal'?'<button class="btn-ghost" data-acao="pago">Marcar pago</button><button class="btn-ghost" data-acao="isento">Isentar</button>':'')
      +'<button class="btn-apagar" data-acao="apagar">Apagar</button>'
      +'</div></section>';
  }).join('');
  document.querySelectorAll('.pedido').forEach(function(card){
    var id=+card.getAttribute('data-id');
    var p=pedidos.filter(function(x){return x.id===id;})[0];
    card.querySelectorAll('button').forEach(function(btn){
      btn.onclick=function(){
        var acao=btn.getAttribute('data-acao');
        var resp=card.querySelector('.resp').value;
        if(acao==='copiar'){
          if(navigator.clipboard)navigator.clipboard.writeText(resp);
          btn.textContent='Copiado!'; setTimeout(function(){btn.textContent='Copiar resposta';},1800); return;
        }
        if(acao==='apagar'&&!confirm('Apagar o nome de '+p.nome+' do livro?'))return;
        var body=(acao==='pago'||acao==='isento')?{acao:'pagamento',id:id,pagamento:acao}
          :acao==='orado'?{acao:'orado',id:id,orado:p.orado?0:1}
          :acao==='salvar'?{acao:'resposta',id:id,resposta:resp}
          :{acao:'apagar',id:id};
        api('POST',body).then(load).catch(function(){alert('Não deu agora. Tenta de novo.');});
      };
    });
  });
}
function load(){
  api('GET').then(function(d){
    document.getElementById('token-card').hidden=true;
    render(d.pedidos||[]);
  }).catch(function(e){
    document.getElementById('token-erro').textContent=
      e.message==='401'?'Chave não reconhecida. Confere e tenta de novo.':'Não consegui abrir agora. Tenta de novo.';
  });
}
document.getElementById('entrar').onclick=function(){
  sessionStorage.setItem('livro-token',document.getElementById('token').value.trim());
  load();
};
if(token())load();
</script></body></html>`;

export async function onRequestGet() {
  return new Response(HTML, {
    headers: {
      "Content-Type": "text/html; charset=utf-8",
      "Cache-Control": "no-store",
      "X-Robots-Tag": "noindex, nofollow",
    },
  });
}

export const onRequestHead = onRequestGet;
