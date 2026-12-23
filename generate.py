#!/usr/bin/env python3
"""Gerador reproduzível do Números da Fonte (versão pública gratuita/SEO).
Uso: BASE_URL=https://numeros-da-fonte.pages.dev python3 generate.py
Sem dependências além da biblioteca padrão do Python 3.
"""
import hashlib, html, json, os, shutil
from pathlib import Path

ROOT = Path(__file__).resolve().parent
DIST = ROOT / "dist"
BASE_URL = os.environ.get("BASE_URL", "https://numeros-da-fonte.pages.dev").rstrip("/")
TODAY = os.environ.get("BUILD_DATE", "2026-12-23")
ASSET_V = "20261223-logo"  # versiona CSS/JS para furar cache antigo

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
    var lang=document.documentElement.lang.indexOf('es')===0?'es':'pt';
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
        ? '<p><strong>Escribe tu nombre. Yo te respondo.</strong> En la comunidad de Jesús te responde te respondemos por tu nombre, y estamos preparando el libro de oración para guardar cada nombre con cariño.</p>'
        : '<p><strong>Escreve teu nome. Eu te respondo.</strong> Na comunidade Jesús te responde a gente responde pelo nome, e estamos preparando o caderno de orações para guardar cada nome com carinho.</p>';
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
    raise ValueError(kind)

def page(lang, path, title, desc, body, alt_path, extra_ld=None):
    u = UI[lang]; other = "es" if lang=="pt" else "pt"
    canon = BASE_URL + path; alt = BASE_URL + alt_path
    ld = {"@context":"https://schema.org","@type":"WebPage","name":title,"description":desc,
          "url":canon,"inLanguage":"pt-BR" if lang=="pt" else "es"}
    return f"""<!DOCTYPE html>
<html lang="{'pt-BR' if lang=='pt' else 'es'}">
<head>
<meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>{esc(title)}</title><meta name="description" content="{esc(desc)}">
<link rel="canonical" href="{esc(canon)}">
<link rel="alternate" hreflang="{'pt-BR' if lang=='pt' else 'es'}" href="{esc(canon)}">
<link rel="alternate" hreflang="{'es' if lang=='pt' else 'pt-BR'}" href="{esc(alt)}">
<link rel="alternate" hreflang="x-default" href="{esc(BASE_URL+url_for('pt','home'))}">
<meta property="og:type" content="website"><meta property="og:title" content="{esc(title)}">
<meta property="og:description" content="{esc(desc)}"><meta property="og:url" content="{esc(canon)}">
<meta property="og:locale" content="{'pt_BR' if lang=='pt' else 'es'}"><meta property="og:site_name" content="Números da Fonte">
<meta name="twitter:card" content="summary"><meta name="twitter:title" content="{esc(title)}"><meta name="twitter:description" content="{esc(desc)}">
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
<header class="site"><a class="logo" href="{url_for(lang,'home')}">{MARK_SVG}Números <span class="gold">da Fonte</span></a>
<nav class="lang"><a href="{url_for('pt','home')}"{' class="on"' if lang=='pt' else ''}>PT</a><a href="{url_for('es','home')}"{' class="on"' if lang=='es' else ''}>ES</a></nav></header>
<main>{body}</main>
<footer>{esc(u['foot'])}</footer>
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
    if kind=="numero": rel.append((url_for(lang,"horas"), u["hours"]))
    seen=set(); rel=[x for x in rel if not (x[0] in seen or seen.add(x[0]))]
    rel_html=" ".join(f'<a href="{h}">{esc(t)}</a>' for h,t in rel)
    return f"""{crumb}<h1 class="num">{esc(label)}</h1>
<article><p class="lead">{esc(r['lead'])}</p>{paras}
<div class="tres"><div><h3>{u['conselho']}</h3><p>{esc(r['conselho'])}</p></div>
<div><h3>{u['direcao']}</h3><p>{esc(r['direcao'])}</p></div>
<div><h3>{u['atencao']}</h3><p>{esc(r['atencao'])}</p></div></div>
<p class="passo"><strong>{u['passo']}:</strong> {esc(r['passo'])}</p>
<p class="decl">“{esc(r['declaracao'])}”</p></article>
<div class="actions"><button id="btn-copy" type="button">{u['copy']}</button>
<button id="btn-share" type="button" class="ghost">{u['share']}</button>
<button id="btn-fav" type="button" class="ghost">{u['fav']}</button></div>
<p class="rel"><strong>{u['related']}:</strong> {rel_html}</p>""", r

def hours_list():
    out=set()
    for h in range(24):
        out.add(f"{h:02d}:{h:02d}")               # horas iguais
        m=int(f"{h:02d}"[::-1])
        if m<60: out.add(f"{h:02d}:{m:02d}")      # espelhadas
    return sorted(out)

def main():
    if DIST.exists(): shutil.rmtree(DIST)
    (DIST/"assets").mkdir(parents=True)
    (DIST/"assets"/"style.css").write_text(CSS,encoding="utf-8")
    (DIST/"assets"/"app.js").write_text(JS,encoding="utf-8")
    (DIST/"favicon.svg").write_text(FAVICON,encoding="utf-8")
    urls=[]
    for lang in ("pt","es"):
        u=UI[lang]; other="es" if lang=="pt" else "pt"
        # Home: abre sem número/leitura; a leitura só aparece após buscar.
        home_body=f"""<div class="hero"><h1>{u['site']}</h1><p class="tag">{u['tag']}</p></div>{search_block(lang)}
<section class="card ritual"><p class="frase">{'Escribe tu nombre. Yo te respondo.' if lang=='es' else 'Escreve teu nome. Eu te respondo.'}</p>
<p>{'En la comunidad <a href="https://www.youtube.com/@jesus.te.responde" rel="noopener">Jesús te responde</a> nadie es un número más: te respondemos por tu nombre. Estamos preparando el libro de oración para guardar cada nombre con cariño, sin vender oración ni prometer resultados.' if lang=='es' else 'Na comunidade <a href="https://www.youtube.com/@jesus.te.responde" rel="noopener">Jesús te responde</a> ninguém é só mais um número: a gente responde pelo nome. Estamos preparando o caderno de orações para guardar cada nome com carinho, sem vender oração nem prometer resultado.'}</p></section>
<section class="card"><h2>{'Cómo funciona' if lang=='es' else 'Como funciona'}</h2><div class="steps">
<div>{'El número apareció para ti: en el reloj, en una placa, en un sueño.' if lang=='es' else 'O número apareceu para você: no relógio, numa placa, num sonho.'}</div>
<div>{'Lee el consejo, la dirección y la atención, sin prisa y sin miedo.' if lang=='es' else 'Leia o conselho, a direção e a atenção, sem pressa e sem medo.'}</div>
<div>{'Haz el paso de hoy. La respuesta se vuelve vida cuando caminas.' if lang=='es' else 'Faça o passo de hoje. A resposta vira vida quando você caminha.'}</div>
</div></section>
<section class="card" id="recentes" hidden></section>
<p class="home-links"><a href="{url_for(lang,'numeros')}">{u['numbers']}</a> ·
<a href="{url_for(lang,'horas')}">{u['hours']}</a> ·
<a href="{url_for(lang,'nome')}">{u['tab_name']}</a></p>"""
        title = "Números da Fonte — significado dos números e horas iguais" if lang=="pt" else "Números de la Fuente — significado de los números y horas iguales"
        desc = "Consulte o número que apareceu para você, horas iguais e o número do seu nome. Leitura direta e simples, em português e espanhol." if lang=="pt" else "Consulta el número que apareció para ti, las horas iguales y el número de tu nombre. Lectura directa y simple, en español y portugués."
        p=url_for(lang,"home")
        site_ld={"@context":"https://schema.org","@type":"WebSite","name":u['site'],"url":BASE_URL+p,
          "inLanguage":"pt-BR" if lang=="pt" else "es",
          "potentialAction":{"@type":"SearchAction","target":BASE_URL+p+"?q={search_term_string}","query-input":"required name=search_term_string"}}
        write_page(p,page(lang,p,title,desc,home_body,url_for(other,"home"),extra_ld=site_ld)); urls.append(p)
        # Nome
        p=url_for(lang,"nome")
        ritual = ('<section class="card ritual"><p class="frase">Escribe tu nombre. Yo te respondo.</p>'
          '<p>Tu nombre tiene un número y una fuerza. En la comunidad <a href="https://www.youtube.com/@jesus.te.responde" rel="noopener">Jesús te responde</a> te respondemos por tu nombre, y estamos preparando el libro de oración para guardar cada nombre con cariño.</p></section>'
          if lang=="es" else
          '<section class="card ritual"><p class="frase">Escreve teu nome. Eu te respondo.</p>'
          '<p>Teu nome tem um número e uma força. Na comunidade <a href="https://www.youtube.com/@jesus.te.responde" rel="noopener">Jesús te responde</a> a gente responde pelo nome, e estamos preparando o caderno de orações para guardar cada nome com carinho.</p></section>')
        body=f"<h1 class='page-title'>{u['tab_name']}</h1>{search_block(lang)}{ritual}"
        title="Número do nome: descubra o seu pelas letras hebraicas" if lang=="pt" else "Número del nombre: descubre el tuyo por las letras hebreas"
        desc="Digite seu nome e veja letra por letra o equivalente hebraico, a soma e a raiz. Simples e direto." if lang=="pt" else "Escribe tu nombre y mira letra por letra el equivalente hebreo, la suma y la raíz. Simple y directo."
        write_page(p,page(lang,p,title,desc,body,url_for(other,"nome"))); urls.append(p)
        # Números 0–999
        for n in range(1000):
            label=str(n); digits=[int(c) for c in label]
            body,r=reading_body(lang,label,digits,"numero")
            theme=DATA[lang][r["root"]][0]
            if lang=="pt":
                title=f"Número {n}: significado — {theme} | Números da Fonte"
                desc=f"Significado espiritual do número {n}: o que ele quer dizer — {theme}. Conselho, direção, atenção e um passo simples para hoje."
            else:
                title=f"Número {n}: significado — {theme} | Números de la Fuente"
                desc=f"Significado espiritual del número {n}: qué quiere decir — {theme}. Consejo, dirección, atención y un paso simple para hoy."
            p=url_for(lang,"numero",label)
            write_page(p,page(lang,p,title,desc,body,url_for(other,"numero",label))); urls.append(p)
        # Horas
        for label in hours_list():
            digits=[int(c) for c in label.replace(":","")]
            body,r=reading_body(lang,label,digits,"hora")
            theme=DATA[lang][r["root"]][0]
            if lang=="pt":
                title=f"Hora igual {label}: significado — {theme} | Números da Fonte"
                desc=f"Significado espiritual da hora {label}: viu no relógio? Veja o recado — {theme}, com conselho, direção e atenção."
            else:
                title=f"Hora igual {label}: significado — {theme} | Números de la Fuente"
                desc=f"Significado espiritual de la hora {label}: ¿la viste en el reloj? Mira el mensaje — {theme}, con consejo, dirección y atención."
            p=url_for(lang,"hora",label)
            write_page(p,page(lang,p,title,desc,body,url_for(other,"hora",label))); urls.append(p)
        # Índices
        p=url_for(lang,"numeros")
        grid="".join(f'<a href="{url_for(lang,"numero",str(n))}">{n}</a>' for n in range(1000))
        body=f"<h1 class='page-title'>{u['numbers']} 0–999</h1><div class='grid'>{grid}</div>"
        title="Todos os números de 0 a 999 — significado | Números da Fonte" if lang=="pt" else "Todos los números del 0 al 999 — significado | Números de la Fuente"
        desc="Índice completo dos números de 0 a 999, cada um com sua leitura direta e simples." if lang=="pt" else "Índice completo de los números del 0 al 999, cada uno con su lectura directa y simple."
        write_page(p,page(lang,p,title,desc,body,url_for(other,"numeros"))); urls.append(p)
        p=url_for(lang,"horas")
        grid="".join(f'<a href="{url_for(lang,"hora",h)}">{h}</a>' for h in hours_list())
        body=f"<h1 class='page-title'>{u['hours']}</h1><div class='grid'>{grid}</div>"
        title="Horas iguais e espelhadas — significado | Números da Fonte" if lang=="pt" else "Horas iguales y espejo — significado | Números de la Fuente"
        desc="Todas as horas iguais e espelhadas, de 00:00 a 23:32, com leitura direta e simples." if lang=="pt" else "Todas las horas iguales y espejo, de 00:00 a 23:32, con lectura directa y simple."
        write_page(p,page(lang,p,title,desc,body,url_for(other,"horas"))); urls.append(p)
    # 404, robots, sitemap
    body404=("<div class='hero'><h1>404</h1><p class='tag'>A Fonte fala através de tudo. Escuta o que esse número veio te dizer.</p></div>"
             "<p style='text-align:center'>Esta página não apareceu para você — mas o seu número pode estar aqui:</p>"
             + search_block("pt") +
             "<p style='text-align:center'><a href='/'>Voltar ao início</a> · <a href='/es/'>Volver al inicio</a></p>")
    (DIST/"404.html").write_text(page("pt","/404.html","Página não encontrada | Números da Fonte","Página não encontrada.",body404,"/es/"),encoding="utf-8")
    (DIST/"_headers").write_text("/assets/*\n  Cache-Control: public, max-age=604800\n/*\n  X-Content-Type-Options: nosniff\n  Referrer-Policy: strict-origin-when-cross-origin\n",encoding="utf-8")
    (DIST/"robots.txt").write_text(f"User-agent: *\nAllow: /\nSitemap: {BASE_URL}/sitemap.xml\n",encoding="utf-8")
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
