#!/usr/bin/env python3
"""Gerador reproduzível do Números da Fonte (versão pública gratuita/SEO).
Uso: BASE_URL=https://numeros-da-fonte.pages.dev python3 generate.py
Sem dependências além da biblioteca padrão do Python 3.
"""
import base64, hashlib, html, json, os, shutil
from pathlib import Path

ROOT = Path(__file__).resolve().parent
DIST = ROOT / "dist"
BASE_URL = os.environ.get("BASE_URL", "https://numeros-da-fonte.pages.dev").rstrip("/")
TODAY = os.environ.get("BUILD_DATE", "2026-12-23")
YT_URL = "https://www.youtube.com/@jesus.te.responde"
ASSET_V = "20261223-livro"  # versiona CSS/JS para furar cache antigo

# Cada algarismo: tema, fase, dom, sombra, cuidar, fazer, soltar,
# conselho, direção, atenção, passo de hoje, declaração.
PT = {
0:("silêncio que prepara","num tempo de pausa, como uma casa antes de acender a luz","abre espaço para o novo nascer","encher o vazio com pressa","do seu descanso","deixar uma coisa em branco hoje","a pressa de responder tudo","Fique quieto um pouco antes de decidir","Comece pelo menor passo possível","Não confunda pausa com fim","apague uma luz, sente-se e diga em voz baixa o que você espera","eu posso começar de novo"),
1:("começo e coragem","num tempo de se levantar e dizer o próprio nome","acende a vontade de começar","querer fazer tudo sozinho e calado","da sua palavra","dar o primeiro passo sem esperar aplauso","o medo de ser visto","Diga o que você quer, com calma e clareza","Ande na direção que você já sabe","Não se apague para caber","escreva seu nome num papel e uma coisa que você vai começar hoje","eu começo, e meu nome conta"),
2:("escuta e companhia","num tempo de conversar, esperar e perceber o outro","ensina a escutar sem perder a si","calar o que sente para não incomodar","das suas relações","pedir e aceitar ajuda de verdade","a ideia de que você precisa aguentar tudo","Escute primeiro, depois fale do seu coração","Caminhe junto, sem se abandonar","Não confunda paz com silêncio forçado","mande uma mensagem sincera para alguém de confiança","eu também conto, e não caminho só"),
3:("voz e alegria","num tempo de falar, criar e deixar a vida respirar","solta a voz e traz leveza","falar para agradar e esconder a dor","da sua alegria","dizer a verdade com carinho","a vergonha de aparecer","Fale simples, do jeito que uma criança entende","Crie uma coisa pequena e mostre","Não ria por fora chorando por dentro","conte para alguém uma coisa boa e uma coisa difícil do seu dia","minha voz tem lugar"),
4:("base e casa","num tempo de arrumar a base e cuidar do que sustenta você","dá chão, ordem e segurança","carregar peso demais sem pedir ajuda","da sua casa e do seu corpo","organizar uma parte de cada vez","o peso que não é seu","Cuide do básico antes do grande","Construa devagar, tijolo por tijolo","Não transforme cuidado em prisão","arrume um canto da casa e descanse nele por cinco minutos","minha base se firma, passo a passo"),
5:("mudança e liberdade","num tempo de movimento, troca e ar novo","abre a janela e mostra outro caminho","fugir de tudo sem terminar nada","da sua liberdade","mudar uma rota pequena com coragem","o que já não cabe em você","Respire antes de virar a página","Escolha a mudança que traz vida","Não confunda liberdade com abandono de si","mude um caminho, um horário ou um hábito pequeno hoje","eu posso mudar e continuar inteiro"),
6:("cuidado e amor","num tempo de cuidar da casa, da família e do coração","abraça, alimenta e reconcilia","cuidar de todos e esquecer de si","de quem você ama, sem se deixar de fora","fazer um gesto de amor concreto","a culpa por descansar","Cuide, mas sente-se também à mesa","Ame com presença, não só com esforço","Não se abandone cuidando dos outros","prepare algo simples para alguém e guarde uma parte para você","eu cuido e também sou cuidado"),
7:("pausa e verdade","num tempo de olhar para dentro e buscar a verdade","afina o ouvido do espírito","se isolar e guardar tudo calado","do seu silêncio","perguntar e esperar a resposta com calma","as vozes que só fazem barulho","Fique a sós um pouco, sem fugir de si","Siga a verdade, mesmo devagar","Não confunda solidão com abandono","fique dez minutos sem tela e escreva o que vier","eu escuto a verdade em mim"),
8:("força e justiça","num tempo de trabalho, força e contas claras","dá firmeza para construir e cobrar o justo","endurecer o coração para não sentir","do seu trabalho e do seu valor","organizar o dinheiro e o tempo com honestidade","a vergonha de pedir o que é justo","Trabalhe com a cabeça erguida","Construa sem pisar em ninguém","Não venda sua paz por pressa","anote o que entra, o que sai e um passo justo para hoje","meu valor não se apaga"),
9:("fim e compaixão","num tempo de fechar um ciclo e perdoar","solta as mãos e abre o coração","segurar o passado até doer","do seu coração cansado","terminar o que precisa terminar","o que já cumpriu seu tempo","Perdoe para ficar leve, no seu tempo","Feche a porta com gratidão","Não carregue ontem nas costas hoje","separe uma coisa para doar ou jogar fora e agradeça","eu solto e fico leve"),
}
ES = {
0:("silencio que prepara","en un tiempo de pausa, como una casa antes de encender la luz","abre espacio para que nazca lo nuevo","llenar el vacío con prisa","de tu descanso","dejar una cosa en blanco hoy","la prisa de responder todo","Quédate quieto un poco antes de decidir","Empieza por el paso más pequeño","No confundas pausa con final","apaga una luz, siéntate y di en voz baja lo que esperas","puedo empezar de nuevo"),
1:("comienzo y valentía","en un tiempo de levantarte y decir tu propio nombre","enciende las ganas de empezar","querer hacerlo todo solo y callado","de tu palabra","dar el primer paso sin esperar aplausos","el miedo a ser visto","Di lo que quieres, con calma y claridad","Camina en la dirección que ya conoces","No te apagues para encajar","escribe tu nombre en un papel y una cosa que empezarás hoy","yo empiezo, y mi nombre cuenta"),
2:("escucha y compañía","en un tiempo de conversar, esperar y percibir al otro","enseña a escuchar sin perderte","callar lo que sientes para no incomodar","de tus relaciones","pedir y aceptar ayuda de verdad","la idea de que debes aguantar todo","Escucha primero, después habla desde tu corazón","Camina acompañado, sin abandonarte","No confundas paz con silencio forzado","envía un mensaje sincero a alguien de confianza","yo también cuento, y no camino solo"),
3:("voz y alegría","en un tiempo de hablar, crear y dejar respirar la vida","suelta la voz y trae ligereza","hablar para agradar y esconder el dolor","de tu alegría","decir la verdad con cariño","la vergüenza de aparecer","Habla simple, como entiende un niño","Crea una cosa pequeña y muéstrala","No rías por fuera llorando por dentro","cuenta a alguien una cosa buena y una difícil de tu día","mi voz tiene lugar"),
4:("base y casa","en un tiempo de ordenar la base y cuidar lo que te sostiene","da suelo, orden y seguridad","cargar demasiado peso sin pedir ayuda","de tu casa y de tu cuerpo","organizar una parte por vez","el peso que no es tuyo","Cuida lo básico antes que lo grande","Construye despacio, ladrillo a ladrillo","No conviertas el cuidado en prisión","ordena un rincón de la casa y descansa ahí cinco minutos","mi base se afirma, paso a paso"),
5:("cambio y libertad","en un tiempo de movimiento, cambio y aire nuevo","abre la ventana y muestra otro camino","huir de todo sin terminar nada","de tu libertad","cambiar una ruta pequeña con valentía","lo que ya no cabe en ti","Respira antes de dar vuelta la página","Elige el cambio que trae vida","No confundas libertad con abandonarte","cambia un camino, un horario o un hábito pequeño hoy","puedo cambiar y seguir entero"),
6:("cuidado y amor","en un tiempo de cuidar la casa, la familia y el corazón","abraza, alimenta y reconcilia","cuidar a todos y olvidarte de ti","de quienes amas, sin dejarte fuera","hacer un gesto de amor concreto","la culpa por descansar","Cuida, pero siéntate también a la mesa","Ama con presencia, no solo con esfuerzo","No te abandones cuidando a otros","prepara algo simple para alguien y guarda una parte para ti","yo cuido y también soy cuidado"),
7:("pausa y verdad","en un tiempo de mirar hacia dentro y buscar la verdad","afina el oído del espíritu","aislarte y guardar todo callado","de tu silencio","preguntar y esperar la respuesta con calma","las voces que solo hacen ruido","Quédate a solas un poco, sin huir de ti","Sigue la verdad, aunque sea despacio","No confundas soledad con abandono","quédate diez minutos sin pantalla y escribe lo que venga","escucho la verdad en mí"),
8:("fuerza y justicia","en un tiempo de trabajo, fuerza y cuentas claras","da firmeza para construir y pedir lo justo","endurecer el corazón para no sentir","de tu trabajo y de tu valor","organizar el dinero y el tiempo con honestidad","la vergüenza de pedir lo justo","Trabaja con la cabeza en alto","Construye sin pisar a nadie","No vendas tu paz por prisa","anota lo que entra, lo que sale y un paso justo para hoy","mi valor no se borra"),
9:("final y compasión","en un tiempo de cerrar un ciclo y perdonar","suelta las manos y abre el corazón","sostener el pasado hasta que duela","de tu corazón cansado","terminar lo que necesita terminar","lo que ya cumplió su tiempo","Perdona para quedar ligero, a tu tiempo","Cierra la puerta con gratitud","No cargues ayer en la espalda hoy","separa una cosa para donar o tirar y agradece","yo suelto y quedo ligero"),
}
DATA = {"pt": PT, "es": ES}

def pick(seed, options):
    h = int(hashlib.sha256(seed.encode()).hexdigest(), 16)
    return options[h % len(options)]

def root_of(digits):
    s = sum(digits)
    while s > 9:
        s = sum(int(c) for c in str(s))
    return s

def esc(s): return html.escape(str(s), quote=True)

POS = {"pt":["o primeiro","o segundo","o terceiro","o quarto","o quinto"],
       "es":["el primero","el segundo","el tercero","el cuarto","el quinto"]}

def pattern_text(lang, label, digits):
    d = DATA[lang]; s = "".join(map(str,digits))
    if len(digits)>1 and len(set(digits))==1:
        return pick(f"rep{lang}{label}", [
            f"O {digits[0]} se repete em {label} como uma batida na porta: {d[digits[0]][2]}, e pede atenção redobrada ao mesmo ponto.",
            f"Em {label}, o mesmo algarismo volta {len(digits)} vezes: não é ruído, é {d[digits[0]][0]} chamando mais alto.",
            f"{label} traz o {digits[0]} de novo e de novo, e o recado é um só, dito sem rodeio: {d[digits[0]][7].lower()}.",
        ] if lang=="pt" else [
            f"El {digits[0]} se repite en {label} como un golpe en la puerta: {d[digits[0]][2]}, y pide atención redoblada al mismo punto.",
            f"En {label}, el mismo dígito vuelve {len(digits)} veces: no es ruido, es {d[digits[0]][0]} llamando más fuerte.",
            f"{label} trae el {digits[0]} una y otra vez, y el mensaje es uno solo, dicho sin rodeos: {d[digits[0]][7].lower()}.",
        ])
    if len(digits)>2 and digits == sorted(digits) and len(set(digits))>1:
        return (f"Os algarismos de {label} sobem como degraus: cada passo prepara o próximo, sem pular etapa."
                if lang=="pt" else f"Los dígitos de {label} suben como escalones: cada paso prepara el siguiente, sin saltar etapas.")
    if len(digits)>2 and digits == sorted(digits, reverse=True) and len(set(digits))>1:
        return (f"Os algarismos de {label} descem como quem volta para casa: é hora de recolher, simplificar e guardar o essencial."
                if lang=="pt" else f"Los dígitos de {label} bajan como quien vuelve a casa: es hora de recoger, simplificar y guardar lo esencial.")
    if len(digits)>2 and s == s[::-1]:
        return (f"{label} se lê igual de ida e de volta, como um espelho: o que você mostra fora pede o mesmo cuidado por dentro."
                if lang=="pt" else f"{label} se lee igual de ida y de vuelta, como un espejo: lo que muestras fuera pide el mismo cuidado por dentro.")
    if 0 in digits and len(digits)>1:
        return (f"O zero dentro de {label} é uma pausa no meio do caminho: respire aí, porque é nessa pausa que a resposta aparece."
                if lang=="pt" else f"El cero dentro de {label} es una pausa en medio del camino: respira ahí, porque en esa pausa aparece la respuesta.")
    return None

def reading(lang, label, digits, kind="numero"):
    """Devolve dict com lead, parágrafos, conselho/direção/atenção, passo, declaração."""
    d = DATA[lang]; first, last = digits[0], digits[-1]; root = root_of(digits)
    total = sum(digits)
    if lang=="pt":
        leads = [
            f"{label} chega para quem está {d[first][1]}: o tema é {d[root][0]}, dito de forma simples — {d[root][7].lower()}.",
            f"Se {label} apareceu para você, preste atenção: você está {d[first][1]}, e a raiz {root} aponta para {d[root][0]}.",
            f"{label} fala de {d[root][0]}: é um recado para quem está {d[first][1]} e precisa de um passo claro.",
            f"Quem vê {label} costuma estar {d[first][1]}, e a resposta de {label} vem pela raiz {root}: {d[root][0]}.",
            f"{label} não grita, ele chama quem está {d[first][1]} para viver {d[root][0]} sem medo.",
            f"O recado de {label} é direto — {d[root][0]} — e encontra você {d[first][1]}.",
        ]
    else:
        leads = [
            f"{label} llega para quien está {d[first][1]}: el tema es {d[root][0]}, dicho de forma simple — {d[root][7].lower()}.",
            f"Si {label} apareció para ti, presta atención: estás {d[first][1]}, y la raíz {root} apunta a {d[root][0]}.",
            f"{label} habla de {d[root][0]}: es un mensaje para quien está {d[first][1]} y necesita un paso claro.",
            f"Quien ve {label} suele estar {d[first][1]}, y la respuesta de {label} viene por la raíz {root}: {d[root][0]}.",
            f"{label} no grita, llama a quien está {d[first][1]} a vivir {d[root][0]} sin miedo.",
            f"El mensaje de {label} es directo — {d[root][0]} — y te encuentra {d[first][1]}.",
        ]
    lead = pick(f"lead{lang}{kind}{label}", leads)
    paras = []
    # Caminhada pelos algarismos (só quando há mais de um e não é repetição pura)
    if len(digits)>1 and len(set(digits))>1:
        parts=[]
        for i,g in enumerate(digits):
            pos = POS[lang][i] if i < len(POS[lang]) else POS[lang][-1]
            if lang=="pt":
                parts.append(pick(f"walk{lang}{label}{i}",[
                    f"{pos.capitalize()} algarismo, o {g}, {d[g][2]}",
                    f"o {g}, {pos}, traz {d[g][0]}",
                    f"{pos} é o {g}: {d[g][0]}, sem complicar",
                ]))
            else:
                parts.append(pick(f"walk{lang}{label}{i}",[
                    f"{pos.capitalize()} dígito, el {g}, {d[g][2]}",
                    f"el {g}, {pos}, trae {d[g][0]}",
                    f"{pos} es el {g}: {d[g][0]}, sin complicar",
                ]))
        joiner = "; " if lang=="pt" else "; "
        paras.append(joiner.join(parts).capitalize()+".")
    pat = pattern_text(lang, label, digits)
    if pat: paras.append(pat)
    # Raiz
    expr = "+".join(map(str,digits))
    if lang=="pt":
        if len(digits)==1:
            paras.append(f"O {label} sozinho já diz tudo: {d[root][2]}. O cuidado é não cair em {d[root][3]}.")
        elif total>9:
            paras.append(f"Somando {expr}, dá {total}, e somando de novo chega ao {root}. É o {root} que manda no fundo de {label}: {d[root][0]}.")
        else:
            paras.append(f"Somando {expr}, dá {root}. É o {root} que manda no fundo de {label}: {d[root][0]}.")
    else:
        if len(digits)==1:
            paras.append(f"El {label} solo ya lo dice todo: {d[root][2]}. El cuidado es no caer en {d[root][3]}.")
        elif total>9:
            paras.append(f"Sumando {expr}, da {total}, y sumando de nuevo llega al {root}. Es el {root} el que manda en el fondo de {label}: {d[root][0]}.")
        else:
            paras.append(f"Sumando {expr}, da {root}. Es el {root} el que manda en el fondo de {label}: {d[root][0]}.")
    # Afazer
    if lang=="pt":
        paras.append(pick(f"afazer{lang}{label}",[
            f"Seu afazer com {label} é claro: cuide {d[root][4]}, faça o movimento de {d[root][5]} e solte {d[root][6]}.",
            f"Com {label}, cuide {d[last][4]}; faça, por {label}: {d[root][5]}; e solte, sem culpa: {d[root][6]}.",
            f"{label} pede três coisas simples: cuidar {d[root][4]}, {d[root][5]} e deixar ir {d[root][6]}.",
        ]))
    else:
        paras.append(pick(f"afazer{lang}{label}",[
            f"Tu tarea con {label} es clara: cuida {d[root][4]}, haz el movimiento de {d[root][5]} y suelta {d[root][6]}.",
            f"Con {label}, cuida {d[last][4]}; haz, por {label}: {d[root][5]}; y suelta, sin culpa: {d[root][6]}.",
            f"{label} pide tres cosas simples: cuidar {d[root][4]}, {d[root][5]} y dejar ir {d[root][6]}.",
        ]))
    # Voz de resgate: abraço, consciência, saída do sentimento, pessoa heroína
    if lang=="pt":
        paras.append(pick(f"rescue{lang}{label}",[
            f"Se você cuida de todo mundo e ninguém pergunta de você, {label} te chama pelo nome: você também conta, e {label} abre uma saída pequena e real para hoje.",
            f"Talvez você sorria para todos e chore calado, e {label} encosta aí com carinho: respire, porque {label} lembra que a sua dor não é o seu nome.",
            f"Você não é só o que resolve, paga, aguenta e sustenta — {label} enxerga a pessoa por trás do esforço, e {label} pede um cuidado concreto com você hoje.",
            f"Se a casa, os filhos, a saúde ou o dinheiro pesam, {label} não te culpa: {label} te abraça, acende a consciência e mostra o próximo passo possível.",
        ]))
    else:
        paras.append(pick(f"rescue{lang}{label}",[
            f"Si cuidas a todo el mundo y nadie pregunta por ti, {label} te llama por tu nombre: tú también cuentas, y {label} abre una salida pequeña y real para hoy.",
            f"Quizás sonríes para todos y lloras en silencio, y {label} se acerca ahí con cariño: respira, porque {label} recuerda que tu dolor no es tu nombre.",
            f"No eres solo quien resuelve, paga, aguanta y sostiene — {label} ve a la persona detrás del esfuerzo, y {label} pide un cuidado concreto contigo hoy.",
            f"Si la casa, los hijos, la salud o el dinero pesan, {label} no te culpa: {label} te abraza, enciende la conciencia y muestra el próximo paso posible.",
        ]))
    # Presença espiritual (variada, sem promessa)
    if lang=="pt":
        paras.append(pick(f"spirit{lang}{label}",[
            f"O Reino do espírito é real, e {label} pode ser um sinal dele no seu dia: conselho, direção e um pedido de atenção, sem medo e sem promessa vazia.",
            f"Anjos e mensageiros existem em seus aspectos, e {label} chega como um toque no ombro: olhe, escute e dê o passo que você já sabe.",
            f"A Fonte fala através de tudo, também através de {label}: não é sorte nem ameaça, é um chamado para acordar e agir com amor.",
            f"Você recebe a frequência que modula em si, e se {label} chamou seu olho, pare um instante e escute o que seu coração já percebeu.",
        ]))
    else:
        paras.append(pick(f"spirit{lang}{label}",[
            f"El Reino del espíritu es real, y {label} puede ser una señal suya en tu día: consejo, dirección y un pedido de atención, sin miedo y sin promesa vacía.",
            f"Los ángeles y mensajeros existen en sus aspectos, y {label} llega como un toque en el hombro: mira, escucha y da el paso que ya conoces.",
            f"La Fuente habla a través de todo, también a través de {label}: no es suerte ni amenaza, es un llamado a despertar y actuar con amor.",
            f"Recibes la frecuencia que modulas en ti, y si {label} llamó tu ojo, detente un instante y escucha lo que tu corazón ya percibió.",
        ]))
    # Tamanho variável: simples menor; composto/repetição maior.
    if len(digits)==1:
        paras = [paras[0], paras[-2], paras[-1]]  # raiz + resgate + espírito
    return {
        "lead": lead, "paras": paras, "root": root,
        "conselho": f"Em {label}: {d[first][7].lower()} — é o que ele sussurra primeiro." if lang=="pt" else f"En {label}: {d[first][7].lower()} — es lo que susurra primero.",
        "direcao": f"Por {label}: {d[root][8].lower()}, porque a raiz {root} aponta para {d[root][0]}." if lang=="pt" else f"Por {label}: {d[root][8].lower()}, porque la raíz {root} apunta a {d[root][0]}.",
        "atencao": f"Em {label}: {d[last][9].lower()}, e vigie {d[last][3]}." if lang=="pt" else f"En {label}: {d[last][9].lower()}, y vigila {d[last][3]}.",
        "passo": (f"Com {label} no coração: {d[root][10]}." if lang=="pt" else f"Con {label} en el corazón: {d[root][10]}."),
        "declaracao": (f"Com o {label}, {d[root][11]}." if lang=="pt" else f"Con el {label}, {d[root][11]}."),
    }

CSS = """
:root{
--bg:#faf5ec;--surface:#fffdf8;--ink:#211a10;--body:#332a1a;--muted:#6b5b3e;
--gold:#8a5f00;--gold-deep:#6e4c00;--gold-soft:#c9a227;--gold-pale:#f6edd8;
--line:#e4d6b8;--radius:20px;--shadow:0 10px 34px rgba(94,70,18,.09);
--bg1:#fbf7ef;--bg2:#faf5ec;--glow:rgba(201,162,39,.16);--track:#f1e7d2;--field:#ffffff;
--placeholder:#8a744a;--sel:#ecd9a3;--btn1:#e0ac2e;--btn2:#bd8514;--btn-ink:#241a05;--active-bg:#fffdf8;
--ritual1:#2a2113;--ritual2:#1d160c;--ritual-line:#3a2d17;--ritual-ink:#efe4cb;--ritual-gold:#e8c96a;
color-scheme:light dark;
--sans:'Inter',-apple-system,'Segoe UI',Roboto,Helvetica,Arial,sans-serif}
@media(prefers-color-scheme:dark){:root{
--bg:#171208;--surface:#221a10;--ink:#f8eed6;--body:#eadfc6;--muted:#c9b48c;
--gold:#e3ba55;--gold-deep:#eec96e;--gold-soft:#c9a227;--gold-pale:#2e2412;
--line:#4a3a1e;--shadow:0 10px 34px rgba(0,0,0,.45);
--bg1:#1d160c;--bg2:#171208;--glow:rgba(201,162,39,.13);--track:#2a2011;--field:#1a1309;
--placeholder:#a68f61;--sel:#5a4514;--btn1:#f0c94f;--btn2:#d9a92b;--btn-ink:#241a05;--active-bg:#453311;
--ritual1:#100c06;--ritual2:#0b0804;--ritual-line:#4a3a1e;--ritual-ink:#f2e7cd;--ritual-gold:#eec96e}}
*{box-sizing:border-box}
html{font-size:18px;scroll-behavior:smooth}
body{margin:0;font-family:var(--sans);color:var(--body);line-height:1.78;
background:radial-gradient(1100px 480px at 50% -160px,var(--glow),transparent 62%),linear-gradient(180deg,var(--bg1),var(--bg2) 320px);min-height:100vh}
::selection{background:var(--sel);color:var(--ink)}
a{color:var(--gold-deep);text-decoration-color:rgba(138,95,0,.4);text-underline-offset:3px;transition:color .18s ease}
a:hover{color:var(--gold)}
header.site{max-width:880px;margin:auto;padding:18px 22px 6px;display:flex;justify-content:space-between;align-items:center;gap:12px}
.logo{display:inline-flex;align-items:center;gap:10px;flex:none;white-space:nowrap;font-family:var(--sans);font-size:clamp(1.05rem,4.8vw,1.3rem);font-weight:700;letter-spacing:-.01em;color:var(--ink);text-decoration:none;line-height:1}
.logo .gold{color:var(--gold)}
.logo svg{flex:none;width:36px;height:36px;display:block}
.lang{display:flex;gap:2px;background:var(--track);border:1px solid var(--line);border-radius:999px;padding:3px}
.lang{flex:none}.lang a{padding:6px 14px;border-radius:999px;text-decoration:none;font-size:.86rem;font-weight:600;color:var(--muted);min-height:44px;display:inline-flex;align-items:center}
.lang a.on{background:var(--active-bg);color:var(--ink);box-shadow:inset 0 0 0 1.5px var(--gold-soft),0 1px 5px rgba(0,0,0,.18)}
main{max-width:720px;margin:auto;padding:14px 22px 64px}
.hero{text-align:center;padding:26px 0 8px}
.eyebrow{margin:0 0 10px;font-size:.78rem;font-weight:600;letter-spacing:.24em;text-transform:uppercase;color:var(--gold)}
.hero h1{font-family:var(--sans);font-weight:700;font-size:clamp(1.55rem,7vw,2.6rem);letter-spacing:-.025em;line-height:1.12;margin:0;color:var(--ink);white-space:nowrap}
.tag{font-family:var(--sans);font-weight:500;font-size:1.12rem;line-height:1.55;color:var(--muted);max-width:30em;margin:14px auto 0;text-wrap:balance}
.rule{display:flex;align-items:center;gap:12px;max-width:220px;margin:22px auto 4px;color:var(--gold-soft)}
.rule::before,.rule::after{content:"";flex:1;height:1px;background:linear-gradient(90deg,transparent,var(--gold-soft))}
.rule::after{background:linear-gradient(90deg,var(--gold-soft),transparent)}
.rule i{width:7px;height:7px;background:var(--gold-soft);transform:rotate(45deg);flex:none}
.card{background:var(--surface);border:1px solid var(--line);border-radius:var(--radius);padding:26px;margin:18px 0;box-shadow:var(--shadow)}
.card h2{font-family:var(--sans);font-size:1.3rem;font-weight:700;letter-spacing:-.01em;color:var(--ink);margin:.1em 0 .6em;text-wrap:balance}
.tabs{display:flex;gap:4px;max-width:430px;margin:22px auto 0;background:var(--track);border:1px solid var(--line);border-radius:999px;padding:4px}
.tabs button{flex:1;margin:0;min-height:46px;border:0;border-radius:999px;background:transparent;color:var(--muted);font-family:var(--sans);font-size:1rem;font-weight:600;cursor:pointer;transition:background .18s ease,color .18s ease,box-shadow .18s ease}
.tabs button.on{background:var(--active-bg);color:var(--ink);box-shadow:inset 0 0 0 1.5px var(--gold-soft),0 2px 8px rgba(0,0,0,.2)}
#painel-numero,#painel-nome{margin-top:14px}
label{display:block;font-weight:600;font-size:.98rem;color:var(--ink);margin-bottom:10px;text-align:center;text-wrap:balance}
input[type=text]{width:100%;font-family:var(--sans);font-size:1.08rem;color:var(--ink);padding:11px 16px;min-height:52px;border:1.5px solid var(--line);border-radius:14px;background:var(--field);transition:border-color .18s ease,box-shadow .18s ease}
input[type=text]::placeholder{color:var(--placeholder);letter-spacing:normal;font-size:1rem}
input[type=text]:focus{outline:none;border-color:var(--gold-soft);box-shadow:0 0 0 4px rgba(201,162,39,.18)}
#q{text-align:center;letter-spacing:.06em;font-size:1.12rem}
button{font-family:var(--sans)}
form button[type=submit]{width:100%;margin-top:12px;min-height:52px;border:0;border-radius:14px;cursor:pointer;
background:linear-gradient(135deg,var(--btn1),var(--btn2));color:var(--btn-ink);font-size:1.02rem;font-weight:600;letter-spacing:.03em;
box-shadow:0 8px 20px rgba(110,76,0,.26);transition:transform .18s ease,box-shadow .18s ease,filter .18s ease}
form button[type=submit]:hover{filter:brightness(1.07);transform:translateY(-1px);box-shadow:0 11px 24px rgba(110,76,0,.3)}
form button[type=submit]:active{transform:translateY(0)}
details{margin-top:16px;color:var(--muted);font-size:.96rem}
summary{cursor:pointer;font-weight:600;color:var(--gold-deep);min-height:44px;display:flex;align-items:center}
.ritual{text-align:center;background:linear-gradient(160deg,var(--ritual1),var(--ritual2));border-color:var(--ritual-line);color:var(--ritual-ink)}
.ritual .frase{font-family:var(--sans);font-weight:600;font-size:1.35rem;letter-spacing:-.01em;line-height:1.35;color:var(--ritual-gold);text-wrap:balance;margin:.15em 0 .5em}
.ritual p{margin:.4em 0}
.ritual a{color:var(--ritual-gold)}
.steps{display:grid;gap:14px;counter-reset:passo}
@media(min-width:640px){.steps{grid-template-columns:1fr 1fr 1fr}}
.steps div{background:var(--field);border:1px solid var(--line);border-radius:16px;padding:18px;font-size:.99rem;line-height:1.65;text-wrap:pretty}
.steps div::before{counter-increment:passo;content:counter(passo);display:flex;align-items:center;justify-content:center;width:38px;height:38px;border:1.5px solid var(--gold-soft);border-radius:50%;font-family:var(--sans);font-size:1.02rem;font-weight:700;color:var(--gold);line-height:1;margin-bottom:12px}
.home-links{display:flex;flex-wrap:wrap;justify-content:center;gap:6px 18px;font-size:.97rem;color:var(--muted);margin:28px 0 0}
.home-links a{white-space:nowrap;padding:6px 2px}
#recentes h2{margin-bottom:.3em}
#recentes p{margin:.2em 0}
.page-title{font-family:var(--sans);font-weight:700;letter-spacing:-.02em;font-size:1.75rem;color:var(--ink);text-align:center;margin:.5em 0 .2em;text-wrap:balance}
.crumb{color:var(--muted);font-size:.9rem;text-align:center;margin:22px 0 0;text-wrap:balance;line-height:1.7}
.crumb a{color:var(--muted);text-decoration:none}
.crumb a:hover{color:var(--gold-deep)}
h1.num{font-family:var(--sans);font-weight:700;letter-spacing:-.03em;font-size:clamp(2.7rem,12vw,4rem);line-height:1.05;text-align:center;margin:.12em 0 .05em;color:var(--ink)}
h1.num::after{content:"";display:block;width:64px;height:2px;margin:16px auto 6px;background:linear-gradient(90deg,transparent,var(--gold-soft),transparent)}
article{font-size:1.06rem;line-height:1.85}
article p{margin:1.05em 0;text-wrap:pretty}
.lead{font-family:var(--sans);font-weight:500;font-size:1.18rem;line-height:1.6;color:var(--ink);text-align:center;margin:.7em auto 1.1em;max-width:32em;text-wrap:balance}
.tres{display:grid;grid-template-columns:1fr;gap:14px;margin:30px 0}
@media(min-width:640px){.tres{grid-template-columns:1fr 1fr 1fr}}
.tres div{background:var(--surface);border:1px solid var(--line);border-top:3px solid var(--gold-soft);border-radius:16px;padding:18px;box-shadow:0 4px 16px rgba(94,70,18,.06)}
.tres h3{margin:.05em 0 .45em;font-size:.95rem;font-weight:600;letter-spacing:.02em;color:var(--gold)}
.tres p{margin:0;font-size:.99rem;line-height:1.65}
.passo{background:var(--gold-pale);border:1px solid var(--line);border-left:4px solid var(--gold-soft);border-radius:14px;padding:16px 20px}
.passo strong{color:var(--gold-deep)}
.decl{font-family:var(--sans);font-weight:600;font-size:1.25rem;line-height:1.45;text-align:center;color:var(--gold-deep);margin:34px auto;max-width:30em;text-wrap:balance}
.actions{display:flex;flex-wrap:wrap;gap:10px;justify-content:center;margin:26px 0}
.actions button{min-height:50px;padding:11px 22px;border-radius:999px;cursor:pointer;font-size:.98rem;font-weight:600;transition:transform .18s ease,box-shadow .18s ease,background .18s ease}
#btn-copy{background:linear-gradient(135deg,var(--btn1),var(--btn2));color:var(--btn-ink);border:0;box-shadow:0 6px 16px rgba(110,76,0,.24)}
#btn-copy:hover{filter:brightness(1.07);transform:translateY(-1px)}
.actions button.ghost{background:var(--surface);color:var(--ink);border:1.5px solid var(--line)}
.actions button.ghost:hover{border-color:var(--gold-soft);background:var(--gold-pale)}
.rel{text-align:center;color:var(--muted);font-size:.95rem;line-height:1.6;margin-top:30px}
.rel strong{display:block;font-size:.95rem;font-weight:600;color:var(--gold);line-height:1.6}
.rel a{display:inline-block;margin:4px 3px;padding:5px 15px;border:1px solid var(--line);border-radius:999px;background:var(--surface);text-decoration:none;line-height:1.7;transition:border-color .18s ease,background .18s ease}
.rel a:hover{border-color:var(--gold-soft);background:var(--gold-pale)}
.chips{display:flex;flex-wrap:wrap;gap:9px;margin:16px 0;justify-content:center}
.chip{background:var(--field);border:1px solid var(--line);border-radius:14px;padding:9px 13px;text-align:center;font-size:.92rem;color:var(--muted);min-width:74px}
.chip b{font-family:var(--sans);font-size:1.4rem;font-weight:700;color:var(--gold-deep);display:block;line-height:1.15}
#nome-resultado h3{font-family:var(--sans);font-size:1.35rem;font-weight:700;letter-spacing:-.01em;color:var(--ink);margin:.9em 0 .3em}
.grid{display:grid;grid-template-columns:repeat(auto-fill,minmax(66px,1fr));gap:9px;margin-top:20px}
.grid a{color:var(--body);background:var(--surface);border:1px solid var(--line);border-radius:12px;padding:11px 4px;text-align:center;text-decoration:none;font-weight:500;transition:border-color .18s ease,background .18s ease}
.grid a:hover{border-color:var(--gold-soft);background:var(--gold-pale)}
.num-sub{display:block;font-size:1.18rem;font-weight:600;letter-spacing:-.01em;color:var(--muted);margin-top:14px;line-height:1.4;text-wrap:balance}
.faq{max-width:640px;margin:34px auto 0;text-align:left}
.faq h2{font-size:1.12rem;font-weight:700;color:var(--ink);text-align:center;margin:0 0 6px}
.faq details{margin:0;border-bottom:1px solid var(--line);padding:4px 2px}
.faq summary{color:var(--ink);font-size:1rem}
.faq p{margin:.2em 0 .9em;font-size:.99rem;line-height:1.7}
.index-intro{text-align:center;color:var(--muted);max-width:34em;margin:10px auto 4px;text-wrap:balance}
.index-h{font-size:1.08rem;font-weight:700;color:var(--ink);text-align:center;margin:30px 0 0}
footer .bridge{display:flex;align-items:center;justify-content:center;gap:10px;margin:0 0 14px;font-size:.98rem}
footer .bridge svg{width:30px;height:30px;flex:none}
footer .bridge a{font-weight:600;text-decoration:none}
footer{max-width:720px;margin:auto;padding:26px 22px 40px;color:var(--muted);font-size:.92rem;line-height:1.65;text-align:center;border-top:1px solid var(--line)}
a:focus-visible,button:focus-visible,summary:focus-visible{outline:3px solid var(--gold);outline-offset:3px;border-radius:6px}
@media(max-width:640px){
main{padding:8px 17px 50px}header.site{padding:16px 17px 2px}
.hero{padding:20px 0 4px}.tag{font-size:1.06rem}
.card{padding:20px 18px;border-radius:18px}
.ritual .frase{font-size:1.22rem}
.lead{font-size:1.1rem}.decl{font-size:1.16rem}
.actions button{flex:1 1 40%}}
@media(prefers-reduced-motion:reduce){*{scroll-behavior:auto!important;transition:none!important}}

.hero-mark svg{width:86px;height:86px;display:block;margin:0 auto 6px}
.flabel{text-align:left;margin:20px 0 8px}
.flabel .hint,.consent .hint{font-weight:400;color:var(--muted);font-size:.92rem}
#livro-form .flabel:first-of-type{margin-top:2px}
textarea{width:100%;font-family:var(--sans);font-size:1.05rem;line-height:1.6;color:var(--ink);padding:12px 16px;border:1.5px solid var(--line);border-radius:14px;background:var(--field);resize:vertical;min-height:96px}
textarea::placeholder{color:var(--placeholder)}
textarea:focus{outline:none;border-color:var(--gold-soft);box-shadow:0 0 0 4px rgba(201,162,39,.18)}
.areas{display:flex;flex-wrap:wrap;gap:9px}
.area{margin:0;cursor:pointer}
.area input{position:absolute;opacity:0;width:1px;height:1px}
.area span{display:inline-flex;align-items:center;min-height:50px;padding:10px 18px;border:1.5px solid var(--line);border-radius:999px;background:var(--field);font-weight:600;font-size:.99rem;color:var(--body);transition:border-color .18s ease,background .18s ease,color .18s ease}
.area input:checked+span{background:var(--gold-pale);border-color:var(--gold-soft);color:var(--ink);box-shadow:inset 0 0 0 1.5px var(--gold-soft)}
.area input:focus-visible+span{outline:3px solid var(--gold);outline-offset:3px}
.consent{display:flex;gap:12px;align-items:flex-start;text-align:left;font-weight:500;margin:22px 0 4px;cursor:pointer;line-height:1.6}
.consent input{width:26px;height:26px;flex:none;margin-top:3px;accent-color:#b8860b}
.hp{position:absolute!important;left:-9999px!important;width:1px!important;height:1px!important;opacity:0}
.priv{color:var(--muted);font-size:.95rem;line-height:1.65;text-align:center;margin:16px 0 0}
.urgencia{color:var(--muted);font-size:.92rem;line-height:1.65;text-align:center;margin:10px auto 0;max-width:34em}
#livro-bemvinda{text-align:center;padding:8px 2px 2px}
#livro-bemvinda svg{width:72px;height:72px;margin:0 auto 4px;display:block}
#livro-bemvinda h2{font-size:1.45rem;margin:.2em 0 .4em}
#livro-bemvinda p{margin:.55em auto;max-width:32em;text-wrap:pretty}
#livro-bemvinda .num-nome{font-size:1.12rem;color:var(--ink)}
#livro-bemvinda .decl{margin:22px auto 10px}
#livro-bemvinda .erro{color:#a33}
#livro-nomes{text-align:center}
#livro-nomes p{margin:.3em 0;color:var(--muted)}
.nomes-lista{font-size:1.06rem;color:var(--ink)!important;line-height:1.9}
.livro-invite{text-align:center}
.livro-invite .frase{font-weight:600;font-size:1.22rem;color:var(--gold-deep);margin:.1em 0 .35em;text-wrap:balance}
.livro-invite p{margin:.3em auto;max-width:32em}
.livro-intro{color:var(--muted);font-size:1.02rem;line-height:1.7;max-width:32em;margin:14px auto 0;text-wrap:balance}
.tipos{display:grid;gap:11px}
.tipo{display:block;position:relative;cursor:pointer;margin:0;text-align:left;border:1.5px solid var(--line);border-radius:16px;background:var(--field);padding:16px 18px;transition:border-color .18s ease,background .18s ease}
.tipo input{position:absolute;opacity:0;width:1px;height:1px}
.tipo:has(input:checked){border-color:var(--gold-soft);background:var(--gold-pale);box-shadow:inset 0 0 0 1.5px var(--gold-soft)}
.tipo:has(input:focus-visible){outline:3px solid var(--gold);outline-offset:3px}
.tipo-t{display:block;font-weight:700;color:var(--ink);font-size:1.04rem;margin-bottom:4px}
.tipo-p{display:block;font-weight:400;color:var(--body);font-size:.98rem;line-height:1.65}
"""

JS = r"""
function stripAccents(s){return s.normalize('NFD').replace(/[\u0300-\u036f]/g,'');}
var HEB={alef:['א','álef',1],bet:['ב','bet',2],gimel:['ג','guímel',3],dalet:['ד','dálet',4],he:['ה','he',5],vav:['ו','vav',6],zayin:['ז','záin',7],het:['ח','het',8],tet:['ט','tet',9],yod:['י','yud',10],kaf:['כ','kaf',20],lamed:['ל','lámed',30],mem:['מ','mem',40],nun:['נ','nun',50],samekh:['ס','sámech',60],ayin:['ע','áyin',70],pe:['פ','pe',80],tsadi:['צ','tsadi',90],qof:['ק','qof',100],resh:['ר','resh',200],shin:['ש','shin',300],tav:['ת','tav',400]};
function calculateName(name,lang){
  var raw=name.trim(); var lower=raw.toLowerCase();
  var items=[]; var i=0;
  function push(src,key){var h=HEB[key];items.push({src:src,heb:h[0],hebName:h[1],value:h[2]});}
  function isVowel(c){return !!c&&'aeiouáéíóúàèìòùâêîôûãõäëïöü'.indexOf(c)>=0;}
  while(i<lower.length){
    var c=lower[i], n=lower[i+1]||'', pair=c+n;
    if(c===' '||c==='-'||c==="'"){i++;continue;}
    if(pair==='ch'){push(pair,'shin');i+=2;continue;}
    if(lang==='pt'&&pair==='lh'){push('l','lamed');push('h','yod');i+=2;continue;}
    if(lang==='pt'&&pair==='nh'){push('n','nun');push('h','yod');i+=2;continue;}
    if(lang==='es'&&pair==='ll'){push(pair,'yod');i+=2;continue;}
    if(pair==='ss'){push(pair,'samekh');i+=2;continue;}
    if(pair==='rr'){push(pair,'resh');i+=2;continue;}
    if(c==='q'&&n==='u'&&'eiéí'.indexOf(lower[i+2]||'')>=0){push('qu','kaf');i+=2;continue;}
    var b=stripAccents(c);
    if(c==='ç'){push(c,'samekh');}
    else if(c==='ñ'){push('n','nun');push('~','yod');}
    else if(b==='a'){push(c,'alef');}
    else if(b==='b'){push(c,'bet');}
    else if(b==='c'){push(c,'eiéí'.indexOf(n)>=0?'samekh':'kaf');}
    else if(b==='d'){push(c,'dalet');}
    else if(b==='e'){push(c,'he');}
    else if(b==='f'){push(c,'pe');}
    else if(b==='g'){push(c,'eiéí'.indexOf(n)>=0?(lang==='es'?'het':'zayin'):'gimel');}
    else if(b==='h'){/* h mudo: não conta */}
    else if(b==='i'){push(c,'yod');}
    else if(b==='j'){push(c,lang==='es'?'het':'zayin');}
    else if(b==='k'){push(c,'kaf');}
    else if(b==='l'){push(c,'lamed');}
    else if(b==='m'){push(c,'mem');}
    else if(b==='n'){push(c,'nun');}
    else if(b==='o'||b==='u'){push(c,'vav');}
    else if(b==='p'){push(c,'pe');}
    else if(b==='q'){push(c,'kaf');}
    else if(b==='r'){push(c,'resh');}
    else if(b==='s'){var prev=lower[i-1]||'';push(c,(lang==='pt'&&isVowel(prev)&&isVowel(n))?'zayin':'samekh');}
    else if(b==='t'){push(c,'tav');}
    else if(b==='v'){push(c,'bet');}
    else if(b==='w'){push(c,'vav');}
    else if(b==='x'){push(c,'shin');}
    else if(b==='y'){push(c,'yod');}
    else if(b==='z'){push(c,'zayin');}
    i++;
  }
  var total=items.reduce(function(a,x){return a+x.value;},0);
  var root=total; while(root>9){root=String(root).split('').reduce(function(a,x){return a+ +x;},0);}
  return {name:raw,items:items,total:total,root:root};
}
if(typeof module!=='undefined'&&module.exports){module.exports={calculateName:calculateName};}
if(typeof document!=='undefined'){
  document.addEventListener('DOMContentLoaded',function(){
    var lang=document.documentElement.lang.indexOf('es')===0?'es':(document.documentElement.lang.indexOf('en')===0?'en':'pt');
    var form=document.getElementById('busca');
    if(form){form.addEventListener('submit',function(e){e.preventDefault();
      var v=document.getElementById('q').value.trim();
      var hm=v.match(/^(\d{1,2})[:h](\d{2})$/);
      if(hm){var hh=('0'+hm[1]).slice(-2);location.href=(lang==='es'?'/es/hora/':'/hora/')+hh+'-'+hm[2]+'/';return;}
      var num=v.replace(/\D/g,'');
      if(!num)return;
      var n=parseInt(num,10);
      if(n<=999){location.href=(lang==='es'?'/es/numero/':'/numero/')+n+'/';}
      else{var r=n;while(r>9){r=String(r).split('').reduce(function(a,x){return a+ +x;},0);}
        location.href=(lang==='es'?'/es/numero/':'/numero/')+r+'/';}
    });}
    var nf=document.getElementById('nome-form');
    if(nf){nf.addEventListener('submit',function(e){e.preventDefault();
      var name=document.getElementById('nome').value;
      if(!name.trim())return;
      var r=calculateName(name,lang);
      var out=document.getElementById('nome-resultado');
      var chips=r.items.map(function(x){return '<span class="chip"><b>'+x.heb+'</b>'+x.src+' · '+x.hebName+' · '+x.value+'</span>';}).join('');
      var soma=r.items.map(function(x){return x.value;}).join(' + ');
      var linkNum=r.total<=999?r.total:r.root;
      var href=(lang==='es'?'/es/numero/':'/numero/')+linkNum+'/';
      var ponte=lang==='es'
        ? '<p><strong>Escribe tu nombre. Yo te respondo.</strong> En la comunidad de Jesús te responde te respondemos por tu nombre. ¿Quieres que oremos por ti? <a href="/es/libro/?nome='+encodeURIComponent(r.name)+'">Guarda tu nombre en el Libro de Oración</a>.</p>'
        : '<p><strong>Escreve teu nome. Eu te respondo.</strong> Na comunidade Jesús te responde a gente responde pelo nome. Queres que a gente ore por ti? <a href="/livro/?nome='+encodeURIComponent(r.name)+'">Guarda teu nome no Livro de Orações</a>.</p>';
      var t=lang==='es'
        ? '<h3>El número de '+r.name+' es '+r.total+'</h3><div class="chips">'+chips+'</div><p>'+soma+' = <b>'+r.total+'</b>. Raíz: <b>'+r.root+'</b>.</p><p><a href="'+href+'">Leer el mensaje del número '+linkNum+' →</a></p>'
        : '<h3>O número de '+r.name+' é '+r.total+'</h3><div class="chips">'+chips+'</div><p>'+soma+' = <b>'+r.total+'</b>. Raiz: <b>'+r.root+'</b>.</p><p><a href="'+href+'">Ler a mensagem do número '+linkNum+' →</a></p>';
      out.innerHTML=t+ponte; out.scrollIntoView({behavior:'smooth'});
    });}
    // ?q=111 vindo da busca do Google (SearchAction)
    var qparam=new URLSearchParams(location.search).get('q');
    if(qparam&&form){document.getElementById('q').value=qparam;form.dispatchEvent(new Event('submit',{cancelable:true}));}
    // Copiar / compartilhar / favoritos / histórico (tudo no aparelho da pessoa)
    var T=lang==='es'?{copied:'¡Copiado!',fav:'Guardado ♥',recent:'Ya consultaste'}:{copied:'Copiado!',fav:'Guardado ♥',recent:'Você já consultou'};
    function copyText(txt,btn){function done(){if(btn){var o=btn.textContent;btn.textContent=T.copied;setTimeout(function(){btn.textContent=o;},1800);}}
      if(navigator.clipboard&&navigator.clipboard.writeText){navigator.clipboard.writeText(txt).then(done).catch(done);}else{done();}}
    var art=document.querySelector('article');
    var bc=document.getElementById('btn-copy'),bs=document.getElementById('btn-share'),bf=document.getElementById('btn-fav');
    if(art&&bc){bc.onclick=function(){copyText(document.title+'\n'+art.innerText.trim()+'\n'+location.href,bc);};}
    if(bs){bs.onclick=function(){var data={title:document.title,text:document.title,url:location.href};
      if(navigator.share){navigator.share(data).catch(function(){});}else{copyText(location.href,bs);}};}
    function load(k){try{return JSON.parse(localStorage.getItem(k)||'[]');}catch(e){return[];}}
    function save(k,v){try{localStorage.setItem(k,JSON.stringify(v));}catch(e){}}
    if(bf){var favs=load('ndf-favs');
      if(favs.some(function(f){return f.u===location.pathname;})){bf.textContent=T.fav;}
      bf.onclick=function(){var f=load('ndf-favs');
        if(!f.some(function(x){return x.u===location.pathname;})){f.unshift({u:location.pathname,t:document.title});save('ndf-favs',f.slice(0,50));}
        bf.textContent=T.fav;};}
    if(art){var hist=load('ndf-hist').filter(function(h){return h.u!==location.pathname;});
      hist.unshift({u:location.pathname,t:document.title.split('|')[0].trim()});save('ndf-hist',hist.slice(0,12));}
    var rec=document.getElementById('recentes');
    if(rec){var items=load('ndf-favs').concat(load('ndf-hist'));
      var seen={},uniq=[];items.forEach(function(h){if(!seen[h.u]){seen[h.u]=1;uniq.push(h);}});
      if(uniq.length){rec.innerHTML='<h2>'+T.recent+'</h2><p>'+uniq.slice(0,8).map(function(h){
        return '<a href="'+h.u+'">'+h.t.replace(/</g,'')+'</a>';}).join(' · ')+'</p>';rec.hidden=false;}}
    var tN=document.getElementById('tab-numero'),tM=document.getElementById('tab-nome');
    if(tN&&tM){var pN=document.getElementById('painel-numero'),pM=document.getElementById('painel-nome');
      tN.onclick=function(){pN.hidden=false;pM.hidden=true;tN.className='on';tM.className='';};
      tM.onclick=function(){pM.hidden=false;pN.hidden=true;tM.className='on';tN.className='';};}

    // Livro de Orações
    var lf=document.getElementById('livro-form');
    if(lf){
      var Llang=lf.getAttribute('data-lang')||lang;
      var pre=new URLSearchParams(location.search).get('nome');
      if(pre){document.getElementById('livro-nome').value=pre.slice(0,80);}
      var EN_ROOT={0:['silence that prepares','leave one thing blank today and breathe','I can begin again'],
        1:['beginning and courage','write your name and one thing you will start today','I begin, and my name counts'],
        2:['listening and company','send a sincere message to someone you trust','I count too, and I do not walk alone'],
        3:['voice and joy','tell someone one good thing and one hard thing about your day','my voice has a place'],
        4:['foundation and home','tidy one corner of your home and rest there five minutes','my foundation grows firm, step by step'],
        5:['change and freedom','change one small path, time or habit today','I can change and stay whole'],
        6:['care and love','prepare something simple for someone and keep a part for you','I care for others and I am cared for too'],
        7:['pause and truth','stay ten minutes without a screen and write what comes','I hear the truth within me'],
        8:['strength and fairness','write down what comes in, what goes out, and one fair step for today','my worth does not fade'],
        9:['ending and compassion','set one thing aside to give away and say thank you','I let go and I am light']};
      var W={
        pt:{guardando:'Guardando…',erro:'Não consegui guardar agora. Respira e tenta de novo em instantes — teu nome importa.',
          titulo:function(n){return n+', teu nome entrou no livro.';},
          orando:'Estamos orando por ti, pelo teu nome.',
          orandoQuem:function(q){return 'E oramos também por '+q+', que tu trouxeste no coração.';},
          area:{familia:'Tua família está nas nossas orações — e tu, que sustentas tanta gente, também és sustentada.',
            saude:'Pedimos força para o teu corpo e paz para a tua mente, um dia de cada vez.',
            trabalho:'Que o trabalho das tuas mãos seja visto e o pão de cada dia não falte na tua mesa.',
            paz:'Que a tua mente descanse esta noite como quem finalmente senta depois de um dia longo.',
            protecao:'Que a luz guarde a tua casa e os teus caminhos, por dentro e por fora.',
            outro:'O que tu guardaste em silêncio, a Fonte já ouviu. Tu não precisas carregar sozinha.'},
          numero:function(t,r,th){return 'O número do teu nome é <b>'+t+'</b> (raiz '+r+') — '+th+'.';},
          passo:function(p){return 'Um passo de luz pra hoje: '+p+'.';},
          ler:function(n){return 'Ler a mensagem do número '+n+' →';},
          fecho:'Como a Fonte me serve, eu te sirvo.',
          canal:'Na comunidade <a href="https://www.youtube.com/@jesus.te.responde" rel="noopener">Jesús te responde</a> a gente continua respondendo pelo nome.',
          outroNome:'Guardar outro nome',
          pessoal:'Teu pedido pessoal ficou guardado com carinho. Te chamamos pelo contato que deixaste antes de qualquer passo — sem compromisso e sem pressa. Enquanto isso, teu nome já está no livro e oro por ti junto com a comunidade, três vezes ao dia.',
          risco:'E escuta: se a dor apertar forte, procura agora alguém perto de ti ou a emergência da tua cidade. Pedir ajuda também é fé em movimento.'},
        es:{guardando:'Guardando…',erro:'No pude guardarlo ahora. Respira e inténtalo de nuevo en unos instantes — tu nombre importa.',
          titulo:function(n){return n+', tu nombre entró en el libro.';},
          orando:'Estamos orando por ti, por tu nombre.',
          orandoQuem:function(q){return 'Y oramos también por '+q+', a quien trajiste en el corazón.';},
          area:{familia:'Tu familia está en nuestras oraciones — y tú, que sostienes a tanta gente, también eres sostenida.',
            saude:'Pedimos fuerza para tu cuerpo y paz para tu mente, un día a la vez.',
            trabalho:'Que el trabajo de tus manos sea visto y el pan de cada día no falte en tu mesa.',
            paz:'Que tu mente descanse esta noche como quien por fin se sienta después de un día largo.',
            protecao:'Que la luz guarde tu casa y tus caminos, por dentro y por fuera.',
            outro:'Lo que guardaste en silencio, la Fuente ya lo escuchó. No necesitas cargarlo sola.'},
          numero:function(t,r,th){return 'El número de tu nombre es <b>'+t+'</b> (raíz '+r+') — '+th+'.';},
          passo:function(p){return 'Un paso de luz para hoy: '+p+'.';},
          ler:function(n){return 'Leer el mensaje del número '+n+' →';},
          fecho:'Como la Fuente me sirve, yo te sirvo.',
          canal:'En la comunidad <a href="https://www.youtube.com/@jesus.te.responde" rel="noopener">Jesús te responde</a> seguimos respondiendo por tu nombre.',
          outroNome:'Guardar otro nombre',
          pessoal:'Tu pedido personal quedó guardado con cariño. Te llamamos por el contacto que dejaste antes de cualquier paso — sin compromiso y sin prisa. Mientras tanto, tu nombre ya está en el libro y oro por ti junto con la comunidad, tres veces al día.',
          risco:'Y escucha: si el dolor aprieta fuerte, busca ahora a alguien cerca de ti o la emergencia de tu ciudad. Pedir ayuda también es fe en movimiento.'},
        en:{guardando:'Keeping…',erro:'I could not keep it just now. Breathe and try again in a moment — your name matters.',
          titulo:function(n){return n+', your name is in the book.';},
          orando:'We are praying for you, by your name.',
          orandoQuem:function(q){return 'And we also pray for '+q+', whom you brought in your heart.';},
          area:{familia:'Your family is in our prayers — and you, who hold so many people up, are held too.',
            saude:'We ask for strength for your body and peace for your mind, one day at a time.',
            trabalho:'May the work of your hands be seen, and may daily bread never be missing from your table.',
            paz:'May your mind rest tonight like someone who finally sits down after a long day.',
            protecao:'May light guard your home and your paths, inside and out.',
            outro:'What you kept in silence, the Source has already heard. You do not have to carry it alone.'},
          numero:function(t,r,th){return 'The number of your name is <b>'+t+'</b> (root '+r+') — '+th+'.';},
          passo:function(p){return 'One step of light for today: '+p+'.';},
          ler:function(n){return 'Read the message of number '+n+' →';},
          fecho:'As the Source serves me, I serve you.',
          canal:'In the <a href="https://www.youtube.com/@jesus.te.responde" rel="noopener">Jesús te responde</a> community we keep answering by name.',
          outroNome:'Keep another name',
          pessoal:'Your personal request is kept with care. We will reach out through the contact you left before any next step — with no commitment and no hurry. Meanwhile, your name is already in the book and I pray for you together with the community, three times a day.',
          risco:'And listen: if the pain presses hard, reach out now to someone near you or your local emergency line. Asking for help is also faith in motion.'}
      };
      var w=W[Llang]||W.pt;
      function escHtml(s){return s.replace(/&/g,'&amp;').replace(/</g,'&lt;').replace(/>/g,'&gt;').replace(/"/g,'&quot;');}
      function firstName(s){return s.trim().split(/\s+/)[0]||s.trim();}
      lf.addEventListener('submit',function(e){
        e.preventDefault();
        var nome=document.getElementById('livro-nome').value.trim();
        if(!nome){document.getElementById('livro-nome').focus();return;}
        var quem=document.getElementById('livro-quem').value.trim();
        var areaEl=lf.querySelector('input[name=area]:checked');
        var area=areaEl?areaEl.value:'';
        var pedido=document.getElementById('livro-pedido').value.trim();
        var pub=lf.querySelector('input[name=publico]').checked;
        var tipoEl=lf.querySelector('input[name=tipo]:checked');
        var tipo=tipoEl?tipoEl.value:'comunidade';
        var contato=document.getElementById('livro-contato').value.trim();
        var hp=lf.querySelector('input[name=site]').value;
        var btn=document.getElementById('livro-btn');
        btn.disabled=true; var btnTxt=btn.textContent; btn.textContent=w.guardando;
        fetch('/api/livro',{method:'POST',headers:{'Content-Type':'application/json'},
          body:JSON.stringify({nome:nome,por_quem:quem,area:area,pedido:pedido,publico:pub?1:0,lang:Llang,tipo:tipo,contato:contato,site:hp})})
        .then(function(r){if(!r.ok)throw new Error(r.status);return r.json();})
        .then(function(){
          var calc=calculateName(nome,Llang==='es'?'es':'pt');
          var rootInfo=Llang==='en'?EN_ROOT[calc.root]:(window.ROOT_TXT&&ROOT_TXT[Llang]?ROOT_TXT[Llang][calc.root]:null);
          var linkNum=calc.total<=999?calc.total:calc.root;
          var href=(Llang==='es'?'/es/numero/':'/numero/')+linkNum+'/';
          var risco=/suicid|matar|morrer|quero morrer|no quiero vivir|quiero morir|kill myself|end my life|sem saída|sin salida/i.test(pedido);
          var html='<h2>'+escHtml(w.titulo(firstName(nome)))+'</h2>'
            +'<p>'+w.orando+'</p>'
            +(quem?'<p>'+escHtml(w.orandoQuem(firstName(quem)))+'</p>':'')
            +(tipo==='pessoal'?'<p>'+w.pessoal+'</p>':'')
            +(area&&w.area[area]?'<p>'+w.area[area]+'</p>':'')
            +(rootInfo?'<p class="num-nome">'+w.numero(calc.total,calc.root,rootInfo[0])+'</p>'
              +'<p>'+w.passo(rootInfo[1])+'</p>'
              +'<p class="decl">“'+rootInfo[2]+'”</p>'
              +'<p><a href="'+href+'">'+w.ler(linkNum)+'</a></p>':'')
            +(risco?'<p><strong>'+w.risco+'</strong></p>':'')
            +'<p>'+w.fecho+'</p><p>'+w.canal+'</p>'
            +'<p><button type="button" class="ghost" id="livro-outro" style="min-height:50px;padding:11px 22px;border-radius:999px;cursor:pointer;font-size:.98rem;font-weight:600;background:var(--surface);color:var(--ink);border:1.5px solid var(--line)">'+w.outroNome+'</button></p>';
          var box=document.getElementById('livro-bemvinda');
          box.innerHTML=html; box.hidden=false; lf.hidden=true;
          box.scrollIntoView({behavior:'smooth'});
          document.getElementById('livro-outro').onclick=function(){
            lf.reset(); lf.hidden=false; box.hidden=true; btn.disabled=false; btn.textContent=btnTxt;
            document.getElementById('livro-nome').focus();};
          loadNames();
        })
        .catch(function(){
          btn.disabled=false; btn.textContent=btnTxt;
          var box=document.getElementById('livro-bemvinda');
          box.innerHTML='<p class="erro">'+w.erro+'</p>'; box.hidden=false;
        });
      });
      lf.querySelectorAll('input[name=tipo]').forEach(function(r){
        r.addEventListener('change',function(){
          document.getElementById('livro-contato-wrap').hidden=
            lf.querySelector('input[name=tipo]:checked').value!=='pessoal';
        });
      });
      function loadNames(){
        fetch('/api/livro/nomes').then(function(r){return r.json();}).then(function(d){
          if(d&&d.nomes&&d.nomes.length){
            document.getElementById('livro-nomes-lista').textContent=d.nomes.join(' · ');
            document.getElementById('livro-nomes').hidden=false;
          }
        }).catch(function(){});
      }
      loadNames();
    }
  });
}
"""

MARK_SVG = """<svg viewBox="0 0 1024 1024" aria-hidden="true" focusable="false"><path d="M 152 470 A 360 360 0 0 0 872 470" fill="none" stroke="#C99A2E" stroke-width="52" stroke-linecap="round"/><path d="M 272 470 A 240 240 0 0 0 752 470" fill="none" stroke="#C99A2E" stroke-width="52" stroke-linecap="round"/><path d="M 392 470 A 120 120 0 0 0 632 470" fill="none" stroke="#C99A2E" stroke-width="52" stroke-linecap="round"/><path d="M512 470 L512 838" stroke="#C99A2E" stroke-width="52" stroke-linecap="round"/><path d="M392 864 L632 864" stroke="#C99A2E" stroke-width="48" stroke-linecap="round"/><path d="M0,-180 C40,-120 45,-70 45,-35 A45 45 0 1 1 -45,-35 C-45,-70 -40,-120 0,-180 Z" transform="translate(152 420)" fill="#C99A2E"/><path d="M0,-180 C40,-120 45,-70 45,-35 A45 45 0 1 1 -45,-35 C-45,-70 -40,-120 0,-180 Z" transform="translate(272 420)" fill="#C99A2E"/><path d="M0,-180 C40,-120 45,-70 45,-35 A45 45 0 1 1 -45,-35 C-45,-70 -40,-120 0,-180 Z" transform="translate(392 420)" fill="#C99A2E"/><path d="M0,-180 C40,-120 45,-70 45,-35 A45 45 0 1 1 -45,-35 C-45,-70 -40,-120 0,-180 Z" transform="translate(632 420)" fill="#C99A2E"/><path d="M0,-180 C40,-120 45,-70 45,-35 A45 45 0 1 1 -45,-35 C-45,-70 -40,-120 0,-180 Z" transform="translate(752 420)" fill="#C99A2E"/><path d="M0,-180 C40,-120 45,-70 45,-35 A45 45 0 1 1 -45,-35 C-45,-70 -40,-120 0,-180 Z" transform="translate(872 420)" fill="#C99A2E"/><path d="M0,-180 C40,-120 45,-70 45,-35 A45 45 0 1 1 -45,-35 C-45,-70 -40,-120 0,-180 Z" transform="translate(512 420) scale(1.33)" fill="#F0C94F"/></svg>"""
FAVICON = """<svg xmlns='http://www.w3.org/2000/svg' viewBox='0 0 64 64'><rect width='64' height='64' rx='14' fill='#171208'/><path d='M12 31 A20 20 0 0 0 52 31' fill='none' stroke='#C99A2E' stroke-width='3.4' stroke-linecap='round'/><path d='M18.7 31 A13.3 13.3 0 0 0 45.3 31' fill='none' stroke='#C99A2E' stroke-width='3.4' stroke-linecap='round'/><path d='M25.3 31 A6.7 6.7 0 0 0 38.7 31' fill='none' stroke='#C99A2E' stroke-width='3.4' stroke-linecap='round'/><path d='M32 31 L32 51' stroke='#C99A2E' stroke-width='3.4' stroke-linecap='round'/><path d='M25 54 L39 54' stroke='#C99A2E' stroke-width='3.2' stroke-linecap='round'/><path d='M0,-10 C2.4,-6.6 2.7,-3.9 2.7,-1.9 A2.7 2.7 0 1 1 -2.7,-1.9 C-2.7,-3.9 -2.4,-6.6 0,-10 Z' transform='translate(12 27)' fill='#C99A2E'/><path d='M0,-10 C2.4,-6.6 2.7,-3.9 2.7,-1.9 A2.7 2.7 0 1 1 -2.7,-1.9 C-2.7,-3.9 -2.4,-6.6 0,-10 Z' transform='translate(18.7 27)' fill='#C99A2E'/><path d='M0,-10 C2.4,-6.6 2.7,-3.9 2.7,-1.9 A2.7 2.7 0 1 1 -2.7,-1.9 C-2.7,-3.9 -2.4,-6.6 0,-10 Z' transform='translate(25.3 27)' fill='#C99A2E'/><path d='M0,-10 C2.4,-6.6 2.7,-3.9 2.7,-1.9 A2.7 2.7 0 1 1 -2.7,-1.9 C-2.7,-3.9 -2.4,-6.6 0,-10 Z' transform='translate(38.7 27)' fill='#C99A2E'/><path d='M0,-10 C2.4,-6.6 2.7,-3.9 2.7,-1.9 A2.7 2.7 0 1 1 -2.7,-1.9 C-2.7,-3.9 -2.4,-6.6 0,-10 Z' transform='translate(45.3 27)' fill='#C99A2E'/><path d='M0,-10 C2.4,-6.6 2.7,-3.9 2.7,-1.9 A2.7 2.7 0 1 1 -2.7,-1.9 C-2.7,-3.9 -2.4,-6.6 0,-10 Z' transform='translate(52 27)' fill='#C99A2E'/><path d='M0,-10 C2.4,-6.6 2.7,-3.9 2.7,-1.9 A2.7 2.7 0 1 1 -2.7,-1.9 C-2.7,-3.9 -2.4,-6.6 0,-10 Z' transform='translate(32 27) scale(1.35)' fill='#F0C94F'/></svg>"""

UI = {
 "pt": dict(site="Números da Fonte", tag="A Fonte fala através de tudo. Escuta o que esse número veio te dizer.",
   search_label="Qual número apareceu?", search_ph="Digite aqui", search_btn="Consultar",
   name_label="Seu nome completo", name_ph="Ex.: Maria Silva", name_btn="Descobrir meu número",
   tab_num="Número", tab_name="Meu nome", home="Início", numbers="Números", hours="Horas iguais",
   conselho="Conselho", direcao="Direção", atencao="Atenção", passo="Faça isso hoje", repita="Repita comigo",
   related="Veja também", root="Raiz", prev="Anterior", next="Próximo", copy="Copiar leitura", share="Compartilhar", fav="Guardar nos favoritos",
   foot="Aqui ninguém te promete milagre, cura, dinheiro ou data — só conselho, direção e um passo de luz para hoje. Mente livre: a verdade não tem lado, ela revela o oculto.",
   rules="Como casamos as letras", rules_text="Cada som do nome casa com a letra hebraica equivalente: a=א (1), e=ה (5), i=י (10), o/u=ו (6), e assim por diante, até tav ת (400). O h mudo não conta. Somamos tudo: esse total é o número do nome, e a raiz mostra a força de base."),
 "es": dict(site="Números de la Fuente", tag="La Fuente habla a través de todo. Escucha lo que este número vino a decirte.",
   search_label="¿Qué número apareció?", search_ph="Escribe aquí", search_btn="Consultar",
   name_label="Tu nombre completo", name_ph="Ej.: María Silva", name_btn="Descubrir mi número",
   tab_num="Número", tab_name="Mi nombre", home="Inicio", numbers="Números", hours="Horas iguales",
   conselho="Consejo", direcao="Dirección", atencao="Atención", passo="Haz esto hoy", repita="Repite conmigo",
   related="Mira también", root="Raíz", prev="Anterior", next="Siguiente", copy="Copiar lectura", share="Compartir", fav="Guardar en favoritos",
   foot="Aquí nadie te promete milagro, cura, dinero o fecha — solo consejo, dirección y un paso de luz para hoy. Mente libre: la verdad no tiene lado, revela lo oculto.",
   rules="Cómo casamos las letras", rules_text="Cada sonido del nombre casa con la letra hebrea equivalente: a=א (1), e=ה (5), i=י (10), o/u=ו (6), y así hasta tav ת (400). La h muda no cuenta. Sumamos todo: ese total es el número del nombre, y la raíz muestra la fuerza de base."),
}

def url_for(lang, kind, label=None):
    p = "/es" if lang=="es" else ""
    if kind=="home": return p+"/" if p else "/"
    if kind=="numero": return f"{p}/numero/{label}/"
    if kind=="hora": return f"{p}/hora/{label.replace(':','-')}/"
    if kind=="numeros": return f"{p}/numeros/"
    if kind=="horas": return f"{p}/horas/"
    if kind=="nome": return f"{p}/{'mi-nombre' if lang=='es' else 'meu-nome'}/"
    if kind=="livro": return f"{p}/{'libro' if lang=='es' else 'livro'}/"
    raise ValueError(kind)

def page(lang, path, title, desc, body, alt_path, extra_ld=None):
    u = UI[lang]; other = "es" if lang=="pt" else "pt"
    canon = BASE_URL + path; alt = BASE_URL + alt_path
    org = {"@type":"Organization","name":"Jesús te responde","url":YT_URL,"sameAs":[YT_URL]}
    ld = {"@context":"https://schema.org","@type":"WebPage","name":title,"description":desc,
          "url":canon,"inLanguage":"pt-BR" if lang=="pt" else "es",
          "isPartOf":{"@type":"WebSite","name":u['site'],"url":BASE_URL+url_for(lang,"home")},
          "publisher":org}
    return f"""<!DOCTYPE html>
<html lang="{'pt-BR' if lang=='pt' else 'es'}">
<head>
<meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<meta name="google-site-verification" content="FeIAtR0vyP1GAhWDE2BnkuKFSJxBVuapcQgTy3AWLls" />
<title>{esc(title)}</title><meta name="description" content="{esc(desc)}">
<link rel="canonical" href="{esc(canon)}">
<link rel="alternate" hreflang="{'pt-BR' if lang=='pt' else 'es'}" href="{esc(canon)}">
<link rel="alternate" hreflang="{'es' if lang=='pt' else 'pt-BR'}" href="{esc(alt)}">
<link rel="alternate" hreflang="x-default" href="{esc(canon if lang=="pt" else alt)}">
<meta name="robots" content="index,follow,max-image-preview:large,max-snippet:-1">
<meta property="og:type" content="website"><meta property="og:title" content="{esc(title)}">
<meta property="og:description" content="{esc(desc)}"><meta property="og:url" content="{esc(canon)}">
<meta property="og:locale" content="{'pt_BR' if lang=='pt' else 'es'}"><meta property="og:site_name" content="{esc(u['site'])}">
<meta property="og:image" content="{BASE_URL}/assets/og.png"><meta property="og:image:width" content="1200"><meta property="og:image:height" content="630">
<meta name="twitter:card" content="summary_large_image"><meta name="twitter:title" content="{esc(title)}"><meta name="twitter:description" content="{esc(desc)}"><meta name="twitter:image" content="{BASE_URL}/assets/og.png">
<meta name="color-scheme" content="light dark">
<meta name="theme-color" media="(prefers-color-scheme: light)" content="#faf5ec">
<meta name="theme-color" media="(prefers-color-scheme: dark)" content="#171208">
<link rel="icon" href="/favicon.svg?v={ASSET_V}" type="image/svg+xml">
<link rel="preconnect" href="https://fonts.googleapis.com">
<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link href="https://fonts.googleapis.com/css2?family=Inter:wght@400;500;600;700&display=swap" rel="stylesheet">
<link rel="stylesheet" href="/assets/style.css?v={ASSET_V}">
<script type="application/ld+json">{json.dumps(ld,ensure_ascii=False)}</script>
{('<script type="application/ld+json">'+json.dumps(extra_ld,ensure_ascii=False)+'</script>') if extra_ld else ''}
</head>
<body>
<header class="site"><a class="logo" href="{url_for(lang,'home')}">{MARK_SVG}{"Números <span class=\"gold\">da Fonte</span>" if lang=="pt" else "Números <span class=\"gold\">de la Fuente</span>"}</a>
<nav class="lang"><a href="{url_for('pt','home')}"{' class="on"' if lang=='pt' else ''}>PT</a><a href="{url_for('es','home')}"{' class="on"' if lang=='es' else ''}>ES</a></nav></header>
<main>{body}</main>
<footer><p class="bridge">{MARK_SVG}<span>{'Escreve teu nome, eu te respondo — na comunidade ' if lang=='pt' else 'Escribe tu nombre, yo te respondo — en la comunidad '}<a href="{YT_URL}" rel="noopener">Jesús te responde</a>{' no YouTube. ' if lang=='pt' else ' en YouTube. '}<a href="{url_for(lang,'livro')}">{'Livro de Orações' if lang=='pt' else 'Libro de Oración'}</a></span></p>{esc(u['foot'])}</footer>
<script src="/assets/app.js?v={ASSET_V}" defer></script>
</body></html>"""

def write_page(path, content):
    f = DIST / path.strip("/") / "index.html" if path != "/" else DIST / "index.html"
    f.parent.mkdir(parents=True, exist_ok=True)
    f.write_text(content, encoding="utf-8")

def search_block(lang):
    u=UI[lang]
    return f"""<div class="tabs"><button id="tab-numero" class="on" type="button">{u['tab_num']}</button>
<button id="tab-nome" type="button">{u['tab_name']}</button></div>
<section class="card" id="painel-numero"><form id="busca">
<label for="q">{u['search_label']}</label>
<input type="text" id="q" inputmode="numeric" placeholder="{u['search_ph']}" autocomplete="off">
<button type="submit">{u['search_btn']}</button></form></section>
<section class="card" id="painel-nome" hidden><form id="nome-form">
<label for="nome">{u['name_label']}</label>
<input type="text" id="nome" placeholder="{u['name_ph']}" autocomplete="name">
<button type="submit">{u['name_btn']}</button></form>
<div id="nome-resultado"></div>
<details><summary>{u['rules']}</summary><p>{u['rules_text']}</p></details></section>"""

def reading_body(lang, label, digits, kind):
    u=UI[lang]; r=reading(lang,label,digits,kind)
    paras="\n".join(f"<p>{esc(p)}</p>" for p in r["paras"])
    if kind=="numero":
        n=int(label); rel=[]
        if n>0: rel.append((url_for(lang,"numero",str(n-1)), f"← {n-1}"))
        if n<999: rel.append((url_for(lang,"numero",str(n+1)), f"{n+1} →"))
        rel.append((url_for(lang,"numero",str(r["root"])), f"{u['root']} {r['root']}"))
        rev=label[::-1].lstrip("0") or "0"
        if rev!=label: rel.append((url_for(lang,"numero",rev), rev))
        crumb=f'<p class="crumb"><a href="{url_for(lang,"home")}">{u["home"]}</a> › <a href="{url_for(lang,"numeros")}">{u["numbers"]}</a> › {label}</p>'
    else:
        rel=[(url_for(lang,"numero",str(r["root"])), f"{u['root']} {r['root']}"),
             (url_for(lang,"horas"), u["hours"])]
        crumb=f'<p class="crumb"><a href="{url_for(lang,"home")}">{u["home"]}</a> › <a href="{url_for(lang,"horas")}">{u["hours"]}</a> › {label}</p>'
    rel.append((url_for(lang,"nome"), u["tab_name"]))
    if kind=="numero":
        rel.append((url_for(lang,"horas"), u["hours"]))
        if len(label)==3 and len(set(label))==1 and int(label[0])<=2:
            hh=label[:2]; rel.append((url_for(lang,"hora",f"{hh}:{hh[1]}{label[2]}"), f"{hh}:{hh[1]}{label[2]}"))
    else:
        num=label.replace(":","").lstrip("0") or "0"
        if int(num)<=999: rel.append((url_for(lang,"numero",num), num))
    seen=set(); rel=[x for x in rel if not (x[0] in seen or seen.add(x[0]))]
    rel_html=" ".join(f'<a href="{h}">{esc(t)}</a>' for h,t in rel)
    if kind=="numero":
        h1sub = f"Significado do número {label}" if lang=="pt" else f"Significado del número {label}"
        if len(label)==3 and len(set(label))==1:
            h1sub += " · número do anjo" if lang=="pt" else " · número de ángel"
    else:
        h1sub = f"Significado da hora igual {label}" if lang=="pt" else f"Significado de la hora espejo {label}"
    theme = DATA[lang][r["root"]][0]
    if lang=="pt":
        q1 = f"O que significa {'ver o número' if kind=='numero' else 'ver a hora'} {label}?"
        q2 = f"Qual é o conselho de {label} para hoje?"
        q3 = f"{label} é um sinal bom ou ruim?"
        a3 = f"{label} não é ameaça nem promessa: é um chamado de atenção para {theme}, com um passo simples e concreto para hoje."
    else:
        q1 = f"¿Qué significa {'ver el número' if kind=='numero' else 'ver la hora'} {label}?"
        q2 = f"¿Cuál es el consejo de {label} para hoy?"
        q3 = f"¿{label} es una señal buena o mala?"
        a3 = f"{label} no es amenaza ni promesa: es un llamado de atención hacia {theme}, con un paso simple y concreto para hoy."
    faq_items=[(q1,r["lead"]),(q2,r["passo"]), (q3,a3)]
    faq_ld={"@context":"https://schema.org","@type":"FAQPage","mainEntity":[
        {"@type":"Question","name":q,"acceptedAnswer":{"@type":"Answer","text":a}} for q,a in faq_items]}
    crumb_ld={"@context":"https://schema.org","@type":"BreadcrumbList","itemListElement":[
        {"@type":"ListItem","position":1,"name":u["home"],"item":BASE_URL+url_for(lang,"home")},
        {"@type":"ListItem","position":2,"name":u["numbers"] if kind=="numero" else u["hours"],
         "item":BASE_URL+url_for(lang,"numeros" if kind=="numero" else "horas")},
        {"@type":"ListItem","position":3,"name":label}]}
    faq_html = ('<section class="faq"><h2>'+("Perguntas sobre "+label if lang=="pt" else "Preguntas sobre "+label)+'</h2>'
        + "".join(f"<details><summary>{esc(q)}</summary><p>{esc(a)}</p></details>" for q,a in faq_items)
        + '<script type="application/ld+json">'+json.dumps(faq_ld,ensure_ascii=False)+'</script>'
        + '<script type="application/ld+json">'+json.dumps(crumb_ld,ensure_ascii=False)+'</script></section>')
    return f"""{crumb}<h1 class="num">{esc(label)}<span class="num-sub">{esc(h1sub)}</span></h1>
<article><p class="lead">{esc(r['lead'])}</p>{paras}
<div class="tres"><div><h3>{u['conselho']}</h3><p>{esc(r['conselho'])}</p></div>
<div><h3>{u['direcao']}</h3><p>{esc(r['direcao'])}</p></div>
<div><h3>{u['atencao']}</h3><p>{esc(r['atencao'])}</p></div></div>
<p class="passo"><strong>{u['passo']}:</strong> {esc(r['passo'])}</p>
<p class="decl">“{esc(r['declaracao'])}”</p></article>
<div class="actions"><button id="btn-copy" type="button">{u['copy']}</button>
<button id="btn-share" type="button" class="ghost">{u['share']}</button>
<button id="btn-fav" type="button" class="ghost">{u['fav']}</button></div>
<p class="rel"><strong>{u['related']}:</strong> {rel_html}</p>{faq_html}{livro_invite(lang)}""", r

def hours_list():
    out=set()
    for h in range(24):
        out.add(f"{h:02d}:{h:02d}")               # horas iguais
        m=int(f"{h:02d}"[::-1])
        if m<60: out.add(f"{h:02d}:{m:02d}")      # espelhadas
    return sorted(out)


# ---------- Livro de Orações ----------
AREAS = ["familia","saude","trabalho","paz","protecao","outro"]
LIVRO = {
 "pt": dict(path="/livro/", alt="/es/libro/",
   title="Livro de Orações — escreve teu nome, a gente ora por ti | Números da Fonte",
   desc="Escreve teu nome no Livro de Orações: guardamos com carinho, oramos por ti e respondemos pelo teu nome, com o número dele. Sem cadastro, sem promessa vazia.",
   h1="Livro de Orações", tag="Escreve teu nome. A gente guarda ele aqui e ora por ti.",
   nome="Teu nome", nome_ph="Como tu queres ser chamado(a)",
   quem="Por quem vamos orar?", quem_hint="(se for por outra pessoa)", quem_ph="Nome da pessoa",
   area="Área da vida", area_hint="(opcional)",
   areas=dict(familia="Família",saude="Saúde",trabalho="Trabalho e dinheiro",paz="Paz no coração",protecao="Proteção",outro="Outro"),
   pedido="Teu pedido", pedido_hint="(em poucas palavras, se quiseres)", pedido_ph="Escreve com o coração…",
   consent="Podem mostrar só meu primeiro nome na página, para outras pessoas orarem junto.",
   consent_hint="O pedido nunca aparece.",
   btn="Guardar meu nome no livro",
   priv="Teu nome e teu pedido ficam só entre nós. Não vendemos oração e não prometemos resultado — só presença, oração e resposta pelo teu nome.",
   urgencia="Se hoje o peso estiver grande demais para carregar sozinha, fala agora com alguém perto de ti — uma pessoa de confiança, um serviço de saúde, a emergência da tua cidade. A oração caminha junto; ela não substitui a mão estendida aí do teu lado.",
   intro="Três vezes ao dia, paro e oro pelos nomes deste livro. Não sou a fonte da graça — sou só o transbordo daquele que é.",
   tipo="Como queres entrar?", tipo_hint="(escolhe um caminho)",
   tipo_com="Livro da comunidade — gratuito",
   tipo_com_p="Teu nome entra no livro e oro por ti junto com a comunidade, nos três momentos do dia. Respondemos pelo teu nome, com o número dele.",
   tipo_pes="Pedido pessoal — atenção individual",
   tipo_pes_p="Dedico tempo e energia só ao teu pedido, nos três momentos do dia, e respondo a ti em particular. Por esse tempo e essa energia há uma contribuição — nunca é comprar oração nem acesso a Deus. Estamos preparando a forma; deixa teu contato (privado) e te chamamos antes, sem compromisso. Teu nome já entra no livro desde agora.",
   contato="Teu contato (WhatsApp ou e-mail)", contato_hint="(só para o pedido pessoal, fica privado)", contato_ph="Para te chamarmos",
   nomes_h="Nomes guardados no livro", nomes_p="Estamos orando por:",
   steps=["Tu escreves teu nome e, se quiseres, o pedido.",
          "Teu nome entra no livro e a gente ora por ti, pelo nome.",
          "Respondemos pelo teu nome, com o número dele."],
   ritual_frase="Escreve teu nome. Eu te respondo.",
   ritual_p='Na comunidade <a href="https://www.youtube.com/@jesus.te.responde" rel="noopener">Jesús te responde</a> ninguém é só mais um número: cada nome é chamado, ouvido e respondido.',
   links='Queres ver o número do teu nome? <a href="/meu-nome/">Descobre aqui</a> · Um número apareceu para ti? <a href="/">Consulta o significado</a>'),
 "es": dict(path="/es/libro/", alt="/livro/",
   title="Libro de Oración — escribe tu nombre, oramos por ti | Números de la Fuente",
   desc="Escribe tu nombre en el Libro de Oración: lo guardamos con cariño, oramos por ti y te respondemos por tu nombre, con su número. Sin registro, sin promesas vacías.",
   h1="Libro de Oración", tag="Escribe tu nombre. Lo guardamos aquí y oramos por ti.",
   nome="Tu nombre", nome_ph="Como quieres que te llamemos",
   quem="¿Por quién vamos a orar?", quem_hint="(si es por otra persona)", quem_ph="Nombre de la persona",
   area="Área de la vida", area_hint="(opcional)",
   areas=dict(familia="Familia",saude="Salud",trabalho="Trabajo y dinero",paz="Paz en el corazón",protecao="Protección",outro="Otro"),
   pedido="Tu pedido", pedido_hint="(en pocas palabras, si quieres)", pedido_ph="Escribe con el corazón…",
   consent="Pueden mostrar solo mi primer nombre en la página, para que otras personas oren conmigo.",
   consent_hint="El pedido nunca aparece.",
   btn="Guardar mi nombre en el libro",
   priv="Tu nombre y tu pedido quedan solo entre nosotros. No vendemos oración y no prometemos resultados — solo presencia, oración y respuesta por tu nombre.",
   urgencia="Si hoy el peso es demasiado grande para cargarlo sola, habla ahora con alguien cerca de ti — una persona de confianza, un servicio de salud, la emergencia de tu ciudad. La oración camina contigo; no reemplaza la mano extendida a tu lado.",
   intro="Tres veces al día me detengo y oro por los nombres de este libro. No soy la fuente de la gracia — soy solo el desborde de Aquel que es.",
   tipo="¿Cómo quieres entrar?", tipo_hint="(elige un camino)",
   tipo_com="Libro de la comunidad — gratuito",
   tipo_com_p="Tu nombre entra en el libro y oro por ti junto con la comunidad, en los tres momentos del día. Te respondemos por tu nombre, con su número.",
   tipo_pes="Pedido personal — atención individual",
   tipo_pes_p="Dedico tiempo y energía solo a tu pedido, en los tres momentos del día, y te respondo en particular. Por ese tiempo y esa energía hay una contribución — nunca es comprar oración ni acceso a Dios. Estamos preparando la forma; deja tu contacto (privado) y te llamamos antes, sin compromiso. Tu nombre ya entra en el libro desde ahora.",
   contato="Tu contacto (WhatsApp o correo)", contato_hint="(solo para el pedido personal, queda privado)", contato_ph="Para llamarte",
   nomes_h="Nombres guardados en el libro", nomes_p="Estamos orando por:",
   steps=["Escribes tu nombre y, si quieres, tu pedido.",
          "Tu nombre entra en el libro y oramos por ti, por tu nombre.",
          "Te respondemos por tu nombre, con su número."],
   ritual_frase="Escribe tu nombre. Yo te respondo.",
   ritual_p='En la comunidad <a href="https://www.youtube.com/@jesus.te.responde" rel="noopener">Jesús te responde</a> nadie es un número más: cada nombre es llamado, escuchado y respondido.',
   links='¿Quieres ver el número de tu nombre? <a href="/es/mi-nombre/">Descúbrelo aquí</a> · ¿Un número apareció para ti? <a href="/es/">Consulta su significado</a>'),
 "en": dict(path="/en/prayer-book/", alt="/es/libro/",
   title="Prayer Book — write your name, we pray for you | Numbers of the Source",
   desc="Write your name in the Prayer Book: we keep it with care, pray for you and answer you by name, with your name's number. No sign-up, no empty promises.",
   h1="Prayer Book", tag="Write your name. We keep it here and pray for you.",
   nome="Your name", nome_ph="How you would like to be called",
   quem="Who shall we pray for?", quem_hint="(if it is for someone else)", quem_ph="That person's name",
   area="Area of life", area_hint="(optional)",
   areas=dict(familia="Family",saude="Health",trabalho="Work and money",paz="Peace of heart",protecao="Protection",outro="Other"),
   pedido="Your prayer request", pedido_hint="(in a few words, if you wish)", pedido_ph="Write from the heart…",
   consent="You may show only my first name on this page, so others can pray with me.",
   consent_hint="Your request never appears.",
   btn="Keep my name in the book",
   priv="Your name and your request stay just between us. We do not sell prayer and we do not promise results — only presence, prayer, and an answer by your name.",
   urgencia="If today the weight is too much to carry alone, please talk now to someone near you — a person you trust, a health service, your local emergency line. Prayer walks with you; it does not replace the hand reaching out beside you.",
   intro="Three times a day I stop and pray for the names in this book. I am not the source of grace — I am only the overflow of the One who is.",
   tipo="How would you like to enter?", tipo_hint="(choose one path)",
   tipo_com="Community book — free",
   tipo_com_p="Your name enters the book and I pray for you together with the community, at the three moments of the day. We answer you by name, with your name's number.",
   tipo_pes="Personal request — individual attention",
   tipo_pes_p="I dedicate time and energy to your request alone, at the three moments of the day, and answer you personally. For that time and energy there is a contribution — it is never buying prayer or access to God. We are preparing how it will work; leave your contact (private) and we will reach out first, with no commitment. Your name enters the book right away.",
   contato="Your contact (WhatsApp or email)", contato_hint="(only for the personal request, kept private)", contato_ph="So we can reach you",
   nomes_h="Names kept in the book", nomes_p="We are praying for:",
   steps=["You write your name and, if you wish, your request.",
          "Your name enters the book and we pray for you, by name.",
          "We answer you by name, with your name's number."],
   ritual_frase="Write your name. I answer you.",
   ritual_p='In the <a href="https://www.youtube.com/@jesus.te.responde" rel="noopener">Jesús te responde</a> community no one is just another number: every name is called, heard and answered.',
   links='Want to see your name\'s number? <a href="/meu-nome/">Find it here</a> · Did a number appear for you? <a href="/">Look up its meaning</a>'),
}

def livro_body(lang):
    L = LIVRO[lang]
    areas = "".join(
        f'<label class="area"><input type="radio" name="area" value="{a}"><span>{esc(L["areas"][a])}</span></label>'
        for a in AREAS)
    steps = "".join(f"<div>{esc(s)}</div>" for s in L["steps"])
    return f"""<div class="hero"><div class="hero-mark">{MARK_SVG}</div>
<h1>{esc(L['h1'])}</h1><p class="tag">{esc(L['tag'])}</p>
<p class="livro-intro">{esc(L['intro'])}</p></div>
<section class="card" id="livro-card">
<form id="livro-form" data-lang="{lang}" novalidate>
<label class="flabel" for="livro-nome">{esc(L['nome'])}</label>
<input type="text" id="livro-nome" name="nome" maxlength="80" placeholder="{esc(L['nome_ph'])}" autocomplete="name" required>
<label class="flabel" for="livro-quem">{esc(L['quem'])} <span class="hint">{esc(L['quem_hint'])}</span></label>
<input type="text" id="livro-quem" name="por_quem" maxlength="80" placeholder="{esc(L['quem_ph'])}" autocomplete="off">
<label class="flabel">{esc(L['area'])} <span class="hint">{esc(L['area_hint'])}</span></label>
<div class="areas">{areas}</div>
<label class="flabel" for="livro-pedido">{esc(L['pedido'])} <span class="hint">{esc(L['pedido_hint'])}</span></label>
<textarea id="livro-pedido" name="pedido" maxlength="600" rows="3" placeholder="{esc(L['pedido_ph'])}"></textarea>
<input type="text" name="site" class="hp" tabindex="-1" autocomplete="off" aria-hidden="true">
<label class="flabel">{esc(L['tipo'])} <span class="hint">{esc(L['tipo_hint'])}</span></label>
<div class="tipos">
<label class="tipo"><input type="radio" name="tipo" value="comunidade" checked>
<span class="tipo-t">{esc(L['tipo_com'])}</span><span class="tipo-p">{esc(L['tipo_com_p'])}</span></label>
<label class="tipo"><input type="radio" name="tipo" value="pessoal">
<span class="tipo-t">{esc(L['tipo_pes'])}</span><span class="tipo-p">{esc(L['tipo_pes_p'])}</span></label>
</div>
<div id="livro-contato-wrap" hidden>
<label class="flabel" for="livro-contato">{esc(L['contato'])} <span class="hint">{esc(L['contato_hint'])}</span></label>
<input type="text" id="livro-contato" name="contato" maxlength="120" placeholder="{esc(L['contato_ph'])}" autocomplete="off">
</div>
<label class="consent"><input type="checkbox" name="publico" value="1"><span>{esc(L['consent'])} <span class="hint">{esc(L['consent_hint'])}</span></span></label>
<button type="submit" id="livro-btn">{esc(L['btn'])}</button>
<p class="priv">{esc(L['priv'])}</p>
<p class="urgencia">{esc(L['urgencia'])}</p>
</form>
<div id="livro-bemvinda" hidden></div>
</section>
<section class="card" id="livro-nomes" hidden><h2>{esc(L['nomes_h'])}</h2>
<p>{esc(L['nomes_p'])}</p><p class="nomes-lista" id="livro-nomes-lista"></p></section>
<section class="card"><div class="steps">{steps}</div></section>
<section class="card ritual"><p class="frase">{esc(L['ritual_frase'])}</p><p>{L['ritual_p']}</p></section>
<p class="home-links">{L['links']}</p>"""

def livro_invite(lang):
    if lang == "es":
        return ('<section class="card livro-invite"><p class="frase">¿Quieres que oremos por ti?</p>'
                '<p>Escribe tu nombre en el <a href="/es/libro/">Libro de Oración</a>. '
                'Lo guardamos con cariño y te respondemos por tu nombre.</p></section>')
    return ('<section class="card livro-invite"><p class="frase">Queres que a gente ore por ti?</p>'
            '<p>Escreve teu nome no <a href="/livro/">Livro de Orações</a>. '
            'A gente guarda com carinho e responde pelo teu nome.</p></section>')

def page_en(path, title, desc, body):
    canon = BASE_URL + path
    ld = {"@context":"https://schema.org","@type":"WebPage","name":title,"description":desc,
          "url":canon,"inLanguage":"en",
          "publisher":{"@type":"Organization","name":"Jesús te responde","url":YT_URL,"sameAs":[YT_URL]}}
    return f"""<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<meta name="google-site-verification" content="FeIAtR0vyP1GAhWDE2BnkuKFSJxBVuapcQgTy3AWLls" />
<title>{esc(title)}</title><meta name="description" content="{esc(desc)}">
<link rel="canonical" href="{esc(canon)}">
<link rel="alternate" hreflang="en" href="{esc(canon)}">
<link rel="alternate" hreflang="pt-BR" href="{BASE_URL}/livro/">
<link rel="alternate" hreflang="es" href="{BASE_URL}/es/libro/">
<meta name="robots" content="index,follow">
<meta property="og:type" content="website"><meta property="og:title" content="{esc(title)}">
<meta property="og:description" content="{esc(desc)}"><meta property="og:url" content="{esc(canon)}">
<meta property="og:locale" content="en"><meta property="og:image" content="{BASE_URL}/assets/og.png">
<meta name="color-scheme" content="light dark">
<meta name="theme-color" media="(prefers-color-scheme: light)" content="#faf5ec">
<meta name="theme-color" media="(prefers-color-scheme: dark)" content="#171208">
<link rel="icon" href="/favicon.svg?v={ASSET_V}" type="image/svg+xml">
<link rel="preconnect" href="https://fonts.googleapis.com">
<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link href="https://fonts.googleapis.com/css2?family=Inter:wght@400;500;600;700&display=swap" rel="stylesheet">
<link rel="stylesheet" href="/assets/style.css?v={ASSET_V}">
<script type="application/ld+json">{json.dumps(ld,ensure_ascii=False)}</script>
</head>
<body>
<header class="site"><a class="logo" href="/">{MARK_SVG}Números <span class="gold">da Fonte</span></a>
<nav class="lang"><a href="/livro/">PT</a><a href="/es/libro/">ES</a><a href="/en/prayer-book/" class="on">EN</a></nav></header>
<main>{body}</main>
<footer><p class="bridge">{MARK_SVG}<span>Write your name, I answer you — in the <a href="{YT_URL}" rel="noopener">Jesús te responde</a> community on YouTube.</span></p>Here no one promises you a miracle, healing, money or a date — only counsel, direction and one step of light for today. A free mind: truth has no side, it reveals what is hidden.</footer>
<script src="/assets/app.js?v={ASSET_V}" defer></script>
</body></html>"""


OG_PNG_B64 = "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P//h7397qMNoUCO73f7gX/84/8sPpp86ldV981FSUvTSv//x/tuv5OflRneGtNSUD9599YE//0FPNPjLXxNstmmnTH7kwfvff/sVfJABEBCeGHaWBiWTZwsYhja1yWU1nbg5rqgX61sjZqckUVSy80igU/HznrKQ2a3iWFpWE2nxdXBVGlrEb76vFYQu+GQJAvPN97UNLR2ErC0+uawmYnbIyjJ0T1nnIpydRwKK6etFaX1rpKK+Ez/hl9WEm9pMzysjyWRnaZCAme65+zZ0gk5jRo946/UXkpISo3juxAljX3rh6Z8HG2eecfprrzzncjmja8yN11919ZWXRP1e8vJyPpv3n1tuukYQBKP6Jzc3+93/vHzzjdeYehUopU8+8eDFvzlP+xPa//8D+pcs+PKD31x4LmPoL4UjRgz9+ov35549p7NPzMrM+Pijt4YOGYRPHEAMA0KV4BGHj0OVYa/f3NtQjiUHq0K+gKK9VaGQcrA8bGoiTYYSX1A+WB7qVHftLg1JJi81ZCnddSSopTEfLiivbwoxTEwnCRmG1jeFPlxQrqWFu44EWWp2hKPuLu3cRTxYHvIFza3AybL0YHk4FOrEmPcFlINVIY4199p5/fKhyjC+94790Bi6l1W0f8CokcMmjBtjyGsZ3nhVVQ0/p9Z2aj5VSXHRyy/8U89M2vixo+687aajrzt18oS/PfZXVt+qgLvvvLl3r8IoBtWwIYM++fCt4uIiEz7OzJ233/jYI39mGcb4a6oSopK777j5zDkzjRoG06ZOfu/tV3Jyss34crPZbE889te7br9Je1dYBOHlF5/Oysww908mvlfxwON/H5ghjFP1LZGdpQHe5BV0P+7ydTaHx9pdPlN3NnIc3VsWqmrsXHaNPWXBykbRvLt2SokvKG/c49d0Y1od+GxxtTW2k4RWgflscXVZtaaZ1Y17/L6giUt/OZZUNop7yjo35VXVKO0tC3GciRGhoqhrd/k6d9ugkh87+ZTO4lmyszRQ34KaE7os+GZxh0kOf3f3rbEpUXPySUhw//u5J202m87zXH/dFcXFRYU9C57552Os7jXigiA88dhfOrvEcciQgW++/q/ERI953XXe3DMfeuA+M848derEG67vXGnNdsb81CkT/vXc32w2q6mD56Ybr/7tXbdoPPiG66/qW9QbnziAGENAGKdUlaze7jXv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gEAIAAAAACAQAgAAAAAIhAAAAAAAAiEAAAAAgEAIAAAAACAQAgAAAAAIhAAAAAAAAiEAAAAAgEAIAAAAACAQAgAAAAAIhAAAAAAAAiEAAAAAEAgBAAAAAARCAAAAAACBEAAAAABAIAQAAAAAEAgBAAAAAARCAAAAAACBEAAAAABAIAQAAAAAEAgBAAAAAARCAAAAAACBEAAAAABAIAQAAAAAEAgBAAAAAARCAAAAAACBEAAAAABAIAQAAAAAEAgBAAAAAARCAAAAAACBEAAAAABAIAQAAAAAEAgBAAAAAARCAAAAAACBEAAAAABAIAQAAAAAAiEAAAAAgEAIAAAAACAQAgAAAAAIhAAAAAAAAiEAAAAAgEAIAAAAACAQAgAAAAAIhAAAAAAAAiEAAAAAgEAIAAAAACAQAgAAAAAIhAAAAAAAAiEAAAAAgEAIAAAAACAQAgAAAAAIhAAAAAAAAiEAAAAAgEAIAAAAACAQAgAAAAAIhAAAAAAAAiEAAAAAgEAIAAAAACAQAgAAAACBEAAAAABAIAQAAAAAEAgBAAAAAARCAAAAAACBEAAAAABAIAQAAAAAEAgBAAAAAARCAAAAAACBEAAAAABAIAQAAAAAEAgBAAAAAARCAAAAAACBEAAAAABAIAQAAAAA9Ij/D2BJTg9CYSwuAAAAAElFTkSuQmCC"

def main():
    if DIST.exists(): shutil.rmtree(DIST)
    (DIST/"assets").mkdir(parents=True)
    (DIST/"assets"/"style.css").write_text(CSS,encoding="utf-8")
    root_txt={lg:{str(d):[DATA[lg][d][0],DATA[lg][d][10],DATA[lg][d][11]] for d in range(10)} for lg in ("pt","es")}
    (DIST/"assets"/"app.js").write_text(JS+"\nvar ROOT_TXT="+json.dumps(root_txt,ensure_ascii=False)+";\n",encoding="utf-8")
    (DIST/"favicon.svg").write_text(FAVICON,encoding="utf-8")
    (DIST/"assets"/"og.png").write_bytes(base64.b64decode(OG_PNG_B64))
    urls=[]
    for lang in ("pt","es"):
        u=UI[lang]; other="es" if lang=="pt" else "pt"
        # Home: abre sem número/leitura; a leitura só aparece após buscar.
        home_body=f"""<div class="hero"><h1>{u['site']}</h1><p class="tag">{u['tag']}</p></div>{search_block(lang)}
<section class="card ritual"><p class="frase">{'Escribe tu nombre. Yo te respondo.' if lang=='es' else 'Escreve teu nome. Eu te respondo.'}</p>
<p>{'En la comunidad <a href="https://www.youtube.com/@jesus.te.responde" rel="noopener">Jesús te responde</a> nadie es un número más: te respondemos por tu nombre. Y en el <a href="/es/libro/">Libro de Oración</a> guardamos tu nombre con cariño y oramos por ti, sin vender oración ni prometer resultados.' if lang=='es' else 'Na comunidade <a href="https://www.youtube.com/@jesus.te.responde" rel="noopener">Jesús te responde</a> ninguém é só mais um número: a gente responde pelo nome. E no <a href="/livro/">Livro de Orações</a> a gente guarda teu nome com carinho e ora por ti.'}</p></section>
<section class="card"><h2>{'Cómo funciona' if lang=='es' else 'Como funciona'}</h2><div class="steps">
<div>{'El número apareció para ti: en el reloj, en una placa, en un sueño.' if lang=='es' else 'O número apareceu para você: no relógio, numa placa, num sonho.'}</div>
<div>{'Lee el consejo, la dirección y la atención, sin prisa y sin miedo.' if lang=='es' else 'Leia o conselho, a direção e a atenção, sem pressa e sem medo.'}</div>
<div>{'Haz el paso de hoy. La respuesta se vuelve vida cuando caminas.' if lang=='es' else 'Faça o passo de hoje. A resposta vira vida quando você caminha.'}</div>
</div></section>
<section class="card" id="recentes" hidden></section>
<p class="home-links"><a href="{url_for(lang,'numeros')}">{u['numbers']}</a> ·
<a href="{url_for(lang,'horas')}">{u['hours']}</a> ·
<a href="{url_for(lang,'nome')}">{u['tab_name']}</a> ·
<a href="{url_for(lang,'livro')}">{'Livro de Orações' if lang=='pt' else 'Libro de Oración'}</a></p>"""
        title = "Significado dos números e horas iguais | Números da Fonte" if lang=="pt" else "Significado de los números y horas espejo | Números de la Fuente"
        desc = "Veja o significado do número que apareceu para você: número do anjo, hora igual no relógio e o número do seu nome. Leitura direta e simples, sem promessa vazia." if lang=="pt" else "Mira el significado del número que apareció para ti: número de ángel, hora espejo en el reloj y el número de tu nombre. Lectura directa y simple, sin promesa vacía."
        p=url_for(lang,"home")
        site_ld={"@context":"https://schema.org","@type":"WebSite","name":u['site'],"url":BASE_URL+p,
          "inLanguage":"pt-BR" if lang=="pt" else "es",
          "publisher":{"@type":"Organization","name":"Jesús te responde","url":YT_URL,"sameAs":[YT_URL]},
          "potentialAction":{"@type":"SearchAction","target":BASE_URL+p+"?q={search_term_string}","query-input":"required name=search_term_string"}}
        write_page(p,page(lang,p,title,desc,home_body,url_for(other,"home"),extra_ld=site_ld)); urls.append(p)
        # Nome
        p=url_for(lang,"nome")
        ritual = ('<section class="card ritual"><p class="frase">Escribe tu nombre. Yo te respondo.</p>'
          '<p>Tu nombre tiene un número y una fuerza. En la comunidad <a href="https://www.youtube.com/@jesus.te.responde" rel="noopener">Jesús te responde</a> te respondemos por tu nombre, y Y en el <a href="/es/libro/">Libro de Oración</a> guardamos tu nombre con cariño y oramos por ti.</p></section>'
          if lang=="es" else
          '<section class="card ritual"><p class="frase">Escreve teu nome. Eu te respondo.</p>'
          '<p>Teu nome tem um número e uma força. Na comunidade <a href="https://www.youtube.com/@jesus.te.responde" rel="noopener">Jesús te responde</a> a gente responde pelo nome, e E no <a href="/livro/">Livro de Orações</a> a gente guarda teu nome com carinho e ora por ti.</p></section>')
        body=f"<h1 class='page-title'>{u['tab_name']}</h1>{search_block(lang)}{ritual}"
        title="Número do seu nome: descubra pelas letras hebraicas | Números da Fonte" if lang=="pt" else "Número de tu nombre: descúbrelo por las letras hebreas | Números de la Fuente"
        desc="Qual é o número do seu nome? Digite e veja letra por letra o equivalente hebraico, a soma e a raiz, com leitura simples e direta." if lang=="pt" else "¿Cuál es el número de tu nombre? Escríbelo y mira letra por letra el equivalente hebreo, la suma y la raíz, con lectura simple y directa."
        write_page(p,page(lang,p,title,desc,body,url_for(other,"nome"))); urls.append(p)
        # Números 0–999
        for n in range(1000):
            label=str(n); digits=[int(c) for c in label]
            body,r=reading_body(lang,label,digits,"numero")
            theme=DATA[lang][r["root"]][0]
            rep3 = len(label)==3 and len(set(label))==1
            if lang=="pt":
                title=f"Significado do número {n} — {theme} | Números da Fonte"
                desc=(f"Número do anjo {n}: significado espiritual de ver {n} — {theme}. Conselho, direção, atenção e um passo simples para hoje." if rep3 else
                      f"Significado espiritual do número {n}: o que quer dizer ver {n} — {theme}. Conselho, direção, atenção e um passo simples para hoje.")
            else:
                title=f"Significado del número {n} — {theme} | Números de la Fuente"
                desc=(f"Número de ángel {n}: significado espiritual de ver {n} — {theme}. Consejo, dirección, atención y un paso simple para hoy." if rep3 else
                      f"Significado espiritual del número {n}: qué quiere decir ver {n} — {theme}. Consejo, dirección, atención y un paso simple para hoy.")
            p=url_for(lang,"numero",label)
            write_page(p,page(lang,p,title,desc,body,url_for(other,"numero",label))); urls.append(p)
        # Horas
        for label in hours_list():
            digits=[int(c) for c in label.replace(":","")]
            body,r=reading_body(lang,label,digits,"hora")
            theme=DATA[lang][r["root"]][0]
            igual = label[:2]==label[3:]
            if lang=="pt":
                title=f"{label} significado: hora {'igual' if igual else 'espelhada'} — {theme} | Números da Fonte"
                desc=f"Viu {label} no relógio? Significado espiritual da hora {'igual' if igual else 'espelhada'} {label}: {theme}, com conselho, direção, atenção e um passo para hoje."
            else:
                title=f"Hora espejo {label}: significado — {theme} | Números de la Fuente"
                desc=f"¿Viste {label} en el reloj? Significado espiritual de la hora espejo {label} (hora igual): {theme}, con consejo, dirección, atención y un paso para hoy."
            p=url_for(lang,"hora",label)
            write_page(p,page(lang,p,title,desc,body,url_for(other,"hora",label))); urls.append(p)
        # Índices
        p=url_for(lang,"numeros")
        grid="".join(f'<a href="{url_for(lang,"numero",str(n))}">{n}</a>' for n in range(1000))
        reps=" ".join(f'<a href="{url_for(lang,"numero",str(n))}">{n}</a>' for n in (111,222,333,444,555,666,777,888,999))
        intro = ("O número apareceu para você? Toque nele e leia o significado, com conselho, direção e atenção." if lang=="pt"
                 else "¿El número apareció para ti? Tócalo y lee su significado, con consejo, dirección y atención.")
        rep_h = "Números repetidos, os mais buscados" if lang=="pt" else "Números repetidos, los más buscados"
        body=(f"<h1 class='page-title'>{u['numbers']} 0–999</h1><p class='index-intro'>{intro}</p>"
              f"<h2 class='index-h'>{rep_h}</h2><p class='rel'>{reps}</p>"
              f"<h2 class='index-h'>{'Todos os números' if lang=='pt' else 'Todos los números'}</h2><div class='grid'>{grid}</div>")
        title="Todos os números de 0 a 999 — significado | Números da Fonte" if lang=="pt" else "Todos los números del 0 al 999 — significado | Números de la Fuente"
        desc="Índice completo dos números de 0 a 999, cada um com sua leitura direta e simples." if lang=="pt" else "Índice completo de los números del 0 al 999, cada uno con su lectura directa y simple."
        write_page(p,page(lang,p,title,desc,body,url_for(other,"numeros"))); urls.append(p)
        p=url_for(lang,"horas")
        iguais=[h for h in hours_list() if h[:2]==h[3:]]
        esp=[h for h in hours_list() if h[:2]!=h[3:]]
        g1="".join(f'<a href="{url_for(lang,"hora",h)}">{h}</a>' for h in iguais)
        g2="".join(f'<a href="{url_for(lang,"hora",h)}">{h}</a>' for h in esp)
        intro = ("Viu uma hora igual no relógio, como 11:11? Toque nela e leia o significado." if lang=="pt"
                 else "¿Viste una hora espejo en el reloj, como 11:11? Tócala y lee su significado.")
        h_esp = "Horas espelhadas" if lang=="pt" else "Horas espejo invertidas"
        body=(f"<h1 class='page-title'>{u['hours']}</h1><p class='index-intro'>{intro}</p>"
              f"<h2 class='index-h'>{u['hours']}</h2><div class='grid'>{g1}</div>"
              f"<h2 class='index-h'>{h_esp}</h2><div class='grid'>{g2}</div>")
        title="Horas iguais: significado de 00:00 a 23:23 | Números da Fonte" if lang=="pt" else "Horas espejo: significado de 00:00 a 23:23 | Números de la Fuente"
        desc="Significado de todas as horas iguais e espelhadas, como 11:11, 22:22 e 12:21. Leitura direta e simples, com conselho e direção." if lang=="pt" else "Significado de todas las horas espejo e iguales, como 11:11, 22:22 y 12:21. Lectura directa y simple, con consejo y dirección."
        write_page(p,page(lang,p,title,desc,body,url_for(other,"horas"))); urls.append(p)
    # Livro de Orações (PT/ES/EN)
    for lg in ("pt","es"):
        L=LIVRO[lg]; p=L["path"]
        write_page(p,page(lg,p,L["title"],L["desc"],livro_body(lg),L["alt"])); urls.append(p)
    L=LIVRO["en"]; p=L["path"]
    write_page(p,page_en(p,L["title"],L["desc"],livro_body("en"))); urls.append(p)
    # 404, robots, sitemap
    body404=("<div class='hero'><h1>404</h1><p class='tag'>A Fonte fala através de tudo. Escuta o que esse número veio te dizer.</p></div>"
             "<p style='text-align:center'>Esta página não apareceu para você — mas o seu número pode estar aqui:</p>"
             + search_block("pt") +
             "<p style='text-align:center'><a href='/'>Voltar ao início</a> · <a href='/es/'>Volver al inicio</a></p>")
    (DIST/"404.html").write_text(page("pt","/404.html","Página não encontrada | Números da Fonte","Página não encontrada.",body404,"/es/"),encoding="utf-8")
    (DIST/"_headers").write_text("/assets/*\n  Cache-Control: public, max-age=604800\n/*\n  X-Content-Type-Options: nosniff\n  Referrer-Policy: strict-origin-when-cross-origin\n",encoding="utf-8")
    (DIST/"robots.txt").write_text(f"User-agent: *\nAllow: /\nDisallow: /livro-admin/\nDisallow: /api/\nSitemap: {BASE_URL}/sitemap.xml\n",encoding="utf-8")
    # Sitemap dividido: índice + partes <30KB (limite de argumento do deploy via CLI)
    entries=[f"<url><loc>{BASE_URL}{u}</loc><lastmod>{TODAY}</lastmod></url>" for u in urls]
    chunks=[entries[i:i+250] for i in range(0,len(entries),250)]
    for i,c in enumerate(chunks,1):
        (DIST/f"sitemap-{i}.xml").write_text('<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n'+"\n".join(c)+"\n</urlset>\n",encoding="utf-8")
    idx="\n".join(f"<sitemap><loc>{BASE_URL}/sitemap-{i}.xml</loc><lastmod>{TODAY}</lastmod></sitemap>" for i in range(1,len(chunks)+1))
    (DIST/"sitemap.xml").write_text(f'<?xml version="1.0" encoding="UTF-8"?>\n<sitemapindex xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n{idx}\n</sitemapindex>\n',encoding="utf-8")
    print(f"Páginas geradas: {len(urls)} (PT+ES) | horas: {len(hours_list())} por idioma | base: {BASE_URL}")

if __name__=="__main__":
    main()
