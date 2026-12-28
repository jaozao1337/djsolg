#!/usr/bin/env python3
"""Gera todas as páginas do site DJ SolG (português e inglês).

Uso:  python3 tools/build.py
Edite os dados abaixo (datas, sets, playlists, depoimentos) e rode de novo.
"""
import html
import os

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))

YOUTUBE = "https://www.youtube.com/@DJjSolG"
INSTAGRAM = "https://www.instagram.com/joaosolagna/"
EMAIL = "djjsolg@gmail.com"
WHATS_LINK = "https://wa.me/5549988075176"
WHATS_SHOW = "(49) 98807-5176"
GOATCOUNTER = "https://djsolg.goatcounter.com/count"  # contador de visitas
PLAYER_VIDEO = "2fLveyACVVw"  # set que toca no botão "Ouvir o SolG"

# ---------------------------------------------------------------- dados
EVENTS = [  # próximas datas (somem sozinhas depois que passam)
    # {"date": "2027-01-10", "show": "10/01", "name": "Nome do evento", "place": "Local · Cidade, SC"},
]

PAST_EVENTS = [  # eventos já realizados, do mais recente para o mais antigo
    {
        "show": "26/12", "show_en": "Dec 26",
        "name": {"pt": "Sunset no Sesteo", "en": "Sunset at Sesteo"},
        "place": "Sesteo Restaurante · Iomerê, SC",
        "maps": "https://www.google.com/maps/place/Sesteo+Restaurante/@-26.9820073,-51.2896202,866m/data=!3m2!1e3!4b1!4m6!3m5!1s0x94e155004e369a1f:0x514e12ca4bb0ac15!8m2!3d-26.9820073!4d-51.2870453!16s%2Fg%2F11yzg5p0cq",
        "video": "",
        "photos": [("assets/eventos/sesteo-por-do-sol.jpg", {"pt": "Pôr do sol rosa sobre o Sesteo, com o letreiro aceso", "en": "Pink sunset over Sesteo with its sign lit"}),
                   ("assets/eventos/sesteo-noite.jpg", {"pt": "O Sesteo iluminado à noite", "en": "Sesteo lit up at night"}),
                   ("assets/eventos/sesteo-pista-noite.jpg", {"pt": "Pista do Sesteo à noite, sob as luzes", "en": "The Sesteo dance floor at night under the lights"}),
                   ("assets/eventos/sesteo-cabine.jpg", {"pt": "DJ SolG na cabine do Sesteo à noite", "en": "DJ SolG in the booth at Sesteo at night"})],
        "reels": [("assets/eventos/sesteo-reel-dia", {"pt": "De dia, com o vale atrás", "en": "Daytime, valley behind"}),
                  ("assets/eventos/sesteo-reel-pista", {"pt": "Pista lotada no pôr do sol", "en": "Packed floor at sunset"}),
                  ("assets/eventos/sesteo-reel-noite", {"pt": "Quando a noite caiu", "en": "When night fell"})],
        "about": {"pt": "Pôr do sol no restaurante Sesteo, no interior de Iomerê: cabine sob o telhado de madeira, varal de luzes e house até a noite cair.",
                  "en": "Sunset at Sesteo restaurant in the countryside of Iomerê, Brazil: a booth under the wooden roof, string lights and house music until nightfall."},
    },
    {
        "show": "19/12", "show_en": "Dec 19",
        "name": {"pt": "Sunset privado", "en": "Private sunset"},
        "place": "Cabana Yuji · Frei Rogério, SC",
        "maps": "", "video": "assets/eventos/yuji-tocando", "reels": [],
        "photos": [("assets/eventos/yuji-lago.jpg", {"pt": "DJ SolG na Cabana Yuji, com o lago e as araucárias ao fundo", "en": "DJ SolG at Cabana Yuji with the lake and araucaria trees behind"}),
                   ("assets/eventos/yuji-controladora.jpg", {"pt": "Mãos na controladora durante o sunset na Cabana Yuji", "en": "Hands on the controller during the Cabana Yuji sunset"})],
        "about": {"pt": "Sunset fechado para convidados na Cabana Yuji, em Frei Rogério: cabine na varanda, vista para o lago e as araucárias, e o céu ficando rosa.",
                  "en": "An invite-only sunset at Cabana Yuji in Frei Rogério, Brazil: a booth on the porch overlooking the lake and araucaria trees as the sky turned pink."},
    },
]

PLAYED = {"pt": ["Sunset no Sesteo · Iomerê, SC", "Sunset privado · Cabana Yuji, Frei Rogério, SC", "Sunset Sino da Paz · Frei Rogério, SC", "Evento privado · Zirig"],
          "en": ["Sunset at Sesteo · Iomerê, SC", "Private sunset · Cabana Yuji, Frei Rogério, SC", "Sunset at Sino da Paz · Frei Rogério, SC", "Private event · Zirig"]}

SETS = [
    {
        "slug": "sunset-sino-da-paz", "video": "2fLveyACVVw",
        "event_url": "https://jaozao1337.github.io/sunsetSino/",
        "cover": "assets/cover-sunset-sino-da-paz.jpg",
        "title": {"pt": "Sunset Sino da Paz", "en": "Sunset at Sino da Paz"},
        "tags": {"pt": ["06/09", "Frei Rogério, SC", "Afro · Deep · Vocal House"],
                 "en": ["Sep 6", "Frei Rogério, SC, Brazil", "Afro · Deep · Vocal House"]},
        "eyebrow": "Afro · Deep · Vocal House",
        "meta": {"pt": "06/09 · Frei Rogério, SC", "en": "Sep 6 · Frei Rogério, SC"},
        "about": {
            "pt": "Um set ao pôr do sol no Sino da Paz, em Frei Rogério (SC), com afro house, deep house e vocal house para acompanhar o fim de tarde.",
            "en": "A sunset set at the Sino da Paz monument in Frei Rogério, Santa Catarina, Brazil, with afro house, deep house and vocal house to ride out the golden hour.",
        },
        "playlists": ["aa42687d-ead1-4111-9637-1cce16ba91ca"],
        "tracklist": [
            {"start": 0, "range": "00:00 – 30:00", "color": "#5B8CFF",
             "name": {"pt": "Fase 1 · Aquecimento", "en": "Phase 1 · Warm-up"},
             "mood": {"pt": "Vibe profunda", "en": "Deep vibes"},
             "tracks": ["&ME – The Rapture Pt.III", "Masšh, Adam Port – All I Got", "Moderat – More Love (Rampa &ME Remix)",
                        "Marten Lou – My Love for You", "Ankhoï – THE FUTURE", "Sébastien Léger – Lanarka"]},
            {"start": 1800, "range": "30:00 – 60:00", "color": "#F0B45A",
             "name": {"pt": "Fase 2 · Groove", "en": "Phase 2 · Groove"},
             "mood": {"pt": "O sol caindo, a galera dançando", "en": "Sun going down, crowd dancing"},
             "tracks": ["Origins – Sweet Love", "Luedji Luna, Maz – Banho de Folhas (Maz Remix)", "Rampa – Les Gout",
                        "Adam Port – Move", "HUGEL – Patadas de Ahogado (Rework)", "Empire Of The Sun – Walking On A Dream (BLOND:ISH Remix)"]},
            {"start": 3600, "range": "60:00 – 90:00", "color": "#FF6B5B",
             "name": {"pt": "Fase 3 · Peak Time", "en": "Phase 3 · Peak Time"},
             "mood": {"pt": "Luzes ligadas, pista quente", "en": "Lights on, floor on fire"},
             "tracks": ["Disclosure – You &amp; Me (Rivo Remix)", "The Temper Trap – Sweet Disposition (VXSION Remix)",
                        "CamelPhat – Cola (Club Mix)", "Warner Case – Summer on the Inside", "Carlita – Mind Off",
                        "Tonic Walter – SIGN", "RÜFÜS DU SOL – On My Knees (Original Mix)"]},
            {"start": 5400, "range": "90:00 – 120:00", "color": "#B98CFF",
             "name": {"pt": "Fase 4 · Grand Finale", "en": "Phase 4 · Grand Finale"},
             "mood": {"pt": "Épico e emocionante", "en": "Epic and emotional"},
             "tracks": ["WhoMadeWho – Heartless (Alex Wann Remix)", "Jan Blomqvist – The Space In Between (Ben Böhmer Remix)",
                        "RÜFÜS DU SOL – Innerbloom", "ODESZA – The Last Goodbye"]},
        ],
    },
    {
        "slug": "funk-zirig", "video": "V6kiNZtof1I",
        "cover": None,
        "title": {"pt": "Set de funk no Zirig", "en": "Funk set at Zirig"},
        "tags": {"pt": ["Ao vivo", "Zirig", "Tech House → Funk", "63 faixas"],
                 "en": ["Live", "Zirig", "Tech House → Funk", "63 tracks"]},
        "eyebrow": "Tech House · Funk",
        "meta": {"pt": "Ao vivo no Zirig", "en": "Live at Zirig"},
        "about": {
            "pt": "Set gravado ao vivo na festa do Zirig. Começa no tech house e vira um baile de mega funk, eletrofunk e submundo.",
            "en": "Recorded live at Zirig's party. It opens with tech house and turns into a full baile of mega funk, eletrofunk and submundo.",
        },
        "playlists": [],
        "tl_lead": {"pt": "As 63 faixas do set, na ordem em que foram tocadas.", "en": "All 63 tracks of the set, in the order they were played."},
        "tracklist": [
            {"start": None, "range": {"pt": "Faixas 01–11", "en": "Tracks 01–11"}, "color": "#B8E04A",
             "name": {"pt": "Abertura · Tech House", "en": "Opening · Tech House"},
             "mood": {"pt": "Groove para esquentar", "en": "Groove to warm up"},
             "tracks": ["Bruno Furlan – Bongoloco (Extended)", "DJ LP – SUBMUNDO ONE MORE TIME", "Slow Sense – Mete Bala", "Eddy M – Naquele Pique", "DJ SHUA – House de Vagabundo", "Beltran – Tira A Roupa", "ENNE (BR) – No Rio", "MU540 – Vou Te Comer Doidão", "SEVEK – Assim", "PAWSA – Rendezvous", "Amine Edge – De Kenner"]},
            {"start": None, "range": {"pt": "Faixas 12–26", "en": "Tracks 12–26"}, "color": "#F0B45A",
             "name": {"pt": "Mega Funk", "en": "Mega Funk"},
             "mood": {"pt": "A pista começa a pular", "en": "The floor starts jumping"},
             "tracks": ["DJ Garcia – Mega Funk Bla Bla Bla", "mc buraga – UMA VEZ E TCHAU (feat. Mc Amandinha Zs)", "Dj Godí – MEGA FUNK DON JUAN", "DJ MUCA – MEGA DESANDE RETRÔ", "XHAKINHA – MEGA FUNK XHAKINHA PAGANDO DE MÁQUINA", "DJ Rodriz – MEGA PROCEDIMENTO DA CASA", "Dj Riquelmi – Ritmo Lilly Wood-mega funk", "DJ Holanda – SENTA SENTA (ANOS 2000)", "Dj Guilherme Borges – Ela Da Palinha", "DJ KELVEN SC – MEGA FUNK VERDE CABULOSO", "DJ Valle – MEGA U CAN'T TOUCH THIS", "DJ ZATELLI – MEGA MACETADA NAS DO JOB", "Kaue MC – Pique Anos 80", "Dj Brenno Paixão – Calor Tropical", "MC BN – Montagem Atari Mistery - Balança o Pepeitin"]},
            {"start": None, "range": {"pt": "Faixas 27–40", "en": "Tracks 27–40"}, "color": "#5B8CFF",
             "name": {"pt": "Eletrofunk", "en": "Eletrofunk"},
             "mood": {"pt": "Medleys e eletrofunk", "en": "Medleys and eletrofunk"},
             "tracks": ["Vinícius Santos – Agora Eu Vou Chama No Pumba - Vincius Santos, Felipe Original", "DJ HUNCHER – SE CONCENTRA ELETROFUNK", "Prexeco – ELA VÊ NOIS PASSANDO - NADIR NETTO, MC VITINHO AVASSALADOR", "CØRLEØNE – MEDLEY DO ADULTÉRIO", "murilo – EletroFunk - BOTA COM VONTADE", "Nadir Netto – SOLTEIRO EU VIM - NADIR NETTO, DJ RAYAN, MC TETEU", "Nadir Netto – EI MOTO TAXI - NADIR NETTO, DJ NETIM, MC Monik do Pix (ELETROFUNK)", "Nadir Netto – TOMA TRA TRA TRA - NADIR NETTO, DJ FOX, MC GW", "Lucas Nascimento – VEM CA PRA ME DAR ELETROFUNK (Dj Fonseca062)", "Prexeco – ELETROFUNK EU GOSTO DO BOLOLO - MC THAIZINHA, NADIR NETTO &amp; BRENDOW", "Brendow – Medley Brendow - (Mc’s Pedrinho, Magrinho, Larissa) v2", "DJ Huncher – LOST ELETROFUNK", "DJ MITO – Penelope Charmosa Vip Eletrofunk - DJ Mito &amp; Boladin 211 (Edit)", "Prexeco – ELETROFUNK SOCANDO FORTE - DJ SKIETER"]},
            {"start": None, "range": {"pt": "Faixas 41–63", "en": "Tracks 41–63"}, "color": "#FF5BA8",
             "name": {"pt": "Submundo &amp; Mandelão", "en": "Submundo &amp; Mandelão"},
             "mood": {"pt": "O baile no talo até o fim", "en": "Full-on baile until the end"},
             "tracks": ["Bezerra Da Silva – A Semente", "acltws – DJ RCS e DJ OREIA 074 - TACO NAS PIRANHA DA ZONA SUL (Slowed Reverb)", "DJ Cali – BRUXARIA YOU WILL SEE", "DJ John Saucer – BINGO LOUCO", "DJ Japão – ULTRA TURN DOWN", "JC NO BEAT – Fein Submundo", "Mc Morena – MTG TAPA NA CARA", "caiohot – AGRESSIVO DO NIRVANA", "DJ GP da ZL – FAIXA 02 - Orquestra Subverso (GP DA ZL) - Mc Santt", "Jhow – Baile Eletrônico", "DJ GP da ZL – FAIXA 03 - Beat Sintético (GP DA ZL) - MC DU JOB", "Dj GBR – SOCA SOCA DO SUBMUNDO (FUNK VERSION)", "HANAI – HANAI, COSTA - MIMOSA 8000", "Smu – Xereca Fenomenal", "Novin Yarp – Novin Yarp, petrus.wav Kevo - NA ONDA DA BOLHA", "DJ Ramonstro – BERIMBAU S4MU3L R0S4", "Chancel DJ – VAI SENTAR PRA TROPA", "DJ Akhenaton – BOCA DE PELO DO SUBMUNDO ( DJ AKHENATON X DJ BLACKZILLA )", "DJ Blakes – SICKO MANDELÃO (Live Version DJ Blakes)", "MC Marlon PH – FUMA DO KUNK 2 DJ Arana, MC Marlon PH e KN de Vila Velha", "shonci – CHEGOU 3", "GP DA ZL – Sorte", "DJ Blakes – Sensação Termica"]},
        ],
    },
]

PLAYLISTS = {  # id: (nome, faixas, capa, descrição pt, descrição en)
    "aa42687d-ead1-4111-9637-1cce16ba91ca": ("Sunset · Sino da Paz 06/09", 24, "sunset-sino-da-paz", "Afro, deep e vocal house do pôr do sol em Frei Rogério", "Afro, deep and vocal house from the Frei Rogério sunset"),
    "11f5bb70-4451-4455-88c1-c7ed7c9eaf8f": ("Plays for Zirig", 57, "plays-for-zirig", "Tech house para a noite toda", "Tech house all night long"),
    "40ef51d9-738f-4762-9b88-174f4165d5cf": ("Afro House Sunset", 135, "afro-house-sunset", "Afro house para o pôr do sol", "Afro house for sunset"),
    "1cbac26a-aa42-4b1a-8296-46b80beb45a5": ("Ma Sunset Season", 159, "ma-sunset-season", "A temporada de sunsets", "Sunset season"),
    "752e7354-6483-4d46-bd71-49cdd79f5a57": ("ELETROALL", 394, "eletroall", "Eletrônica de todos os estilos", "Electronic music of every style"),
    "d8c4ec76-af31-4b2b-ae87-27aabc2e5730": ("MegaFunk Ziri 2026", 51, "megafunk-ziri-2026", "Os mega funks atualizados do ano", "This year's mega funk, updated"),
    "524c504f-32d4-4731-9283-2b8c0552b716": ("Techno Funk", 73, "techno-funk", "Funk com pegada techno", "Funk with a techno edge"),
    "7febcddd-f694-41b9-b138-3c3ead0d725c": ("Funk Hits", 61, "funk-hits", "Os funks que todo mundo canta", "The funk everyone sings along to"),
    "3d05ce19-5029-4ba5-89e7-6f37420f19c3": ("Mega Funk Ziri Full", 323, "mega-funk-ziri-full", "A coleção completa de mega funk", "The complete mega funk collection"),
    "dfc05be4-8d40-4f48-a00e-921e539c6a8e": ("Us Mega Né Guri", 64, "us-mega-ne-guri", "Edição YouTube dos mega funks", "YouTube edition of the mega funks"),
}

PL_GROUPS = [
    ({"pt": "Sets que já toquei", "en": "Sets I've played"},
     {"pt": "As músicas do set do Sino da Paz, que está no vídeo acima.", "en": "The tracks from the Sino da Paz set in the video above."},
     ["aa42687d-ead1-4111-9637-1cce16ba91ca"]),
    ({"pt": "House, Tech House &amp; Sunset", "en": "House, Tech House &amp; Sunset"},
     {"pt": "Para o fim de tarde e para esquentar a pista.", "en": "For late afternoons and warming up the dance floor."},
     ["11f5bb70-4451-4455-88c1-c7ed7c9eaf8f", "40ef51d9-738f-4762-9b88-174f4165d5cf", "1cbac26a-aa42-4b1a-8296-46b80beb45a5", "752e7354-6483-4d46-bd71-49cdd79f5a57"]),
    ({"pt": "Funk", "en": "Funk"},
     {"pt": "Mega funk, techno funk e os hits.", "en": "Mega funk, techno funk and the hits."},
     ["d8c4ec76-af31-4b2b-ae87-27aabc2e5730", "524c504f-32d4-4731-9283-2b8c0552b716", "7febcddd-f694-41b9-b138-3c3ead0d725c", "3d05ce19-5029-4ba5-89e7-6f37420f19c3", "dfc05be4-8d40-4f48-a00e-921e539c6a8e"]),
]

TESTIMONIALS = [  # depoimentos: (frase, nome, {"pt": relação, "en": relação}); vazio = seção some
]

GENRES = [
    ("Tech House", {"pt": "124–128 BPM · pista quente", "en": "124–128 BPM · peak groove"}),
    ("Afro House", {"pt": "118–124 BPM · percussão e groove", "en": "118–124 BPM · percussion and groove"}),
    ("Organic House", {"pt": "110–120 BPM · pôr do sol", "en": "110–120 BPM · sunset"}),
    ("Melodic Techno", {"pt": "122–128 BPM · emoção e pico", "en": "122–128 BPM · emotion and peak"}),
    ("Techno Funk", {"pt": "~128 BPM · grave forte", "en": "~128 BPM · heavy low end"}),
    ("Mega Funk", {"pt": "130 BPM · pista pulando", "en": "130 BPM · crowd jumping"}),
]

GEAR = {
    "pt": ["Controladora Pioneer DJ DDJ-FLX2", "Notebook com software de DJ", "Mesa alta para a cabine",
           "Todos os cabos de áudio e energia do equipamento", "Iluminação: 2 bastões de LED e 1 bastão de luz JBL",
           "Tripé e câmera para gravar o set"],
    "en": ["Pioneer DJ DDJ-FLX2 controller", "Laptop with DJ software", "Tall DJ table (booth)",
           "All audio and power cables for the gear", "Lighting: 2 LED light bars and 1 JBL light stick",
           "Tripod and camera to record the set"],
}
RIDER = {
    "pt": ["Energia elétrica perto da cabine (tomadas para o notebook e as luzes)",
           "Sistema de som do local (caixas/PA) com entrada para a controladora — eu levo os cabos"],
    "en": ["Power outlets near the booth (for the laptop and lights)",
           "The venue's sound system (speakers/PA) with an input for the controller — I bring the cables"],
}

# ---------------------------------------------------------------- textos
T = {
    "pt": {
        "lang": "pt-BR", "other": "en", "other_label": "EN", "other_name": "English",
        "nav": [("#eventos", "Eventos"), ("#sets", "Sets"), ("#playlists", "Playlists"), ("#sobre", "Sobre"), ("#galeria", "Galeria")],
        "hire": "Contratar", "title": "DJ SolG — Tech &amp; Afro House",
        "desc": "DJ SolG (João Pedro Solagna) — Tech House, Afro House e Funk. Sets, playlists, agenda e orçamento para eventos.",
        "next": "Próxima data", "last": "Último evento", "recent": "Últimos eventos", "recent_lead": "Os sunsets mais recentes, com fotos e vídeo de cada noite.", "maps": "Ver no mapa ↗", "private": "Evento privado", "live_at": "Ao vivo no", "sound_on": "Ligar som", "sound_off": "Tirar som", "hero_lead": "DJ de Tech House, Afro House e Funk para sunsets, festas e eventos. Controladora, luzes e câmera próprias — é só ter o som do local.", "watch": "Assistir aos sets", "quote_btn": "Pedir orçamento",
        "sets_lead": "Dê o play aqui mesmo. Os sets novos saem primeiro no canal do YouTube.",
        "set_page": "Ver a página do set →", "event_page": "Página do evento ↗", "event_lead": "A página de divulgação que foi feita para o evento.", "yt_title": "DJ SolG no YouTube", "yt_open": "Abrir o canal",
        "pl_lead": "As seleções do SolG no Tidal. Clique em \"Ouvir aqui\" para abrir o player; quem não assina o Tidal ouve trechos de 30 segundos.",
        "tracks": "faixas", "listen": "Ouvir aqui", "open_tidal": "Abrir no Tidal ↗",
        "agenda": "Agenda", "ended": "Encerrado", "region": "Santa Catarina, Brasil", "see_event": "Ver evento", "empty": "Novas datas em breve. Siga o <a href=\"%s\" target=\"_blank\" rel=\"noopener\">@joaosolagna</a> para saber primeiro." % INSTAGRAM,
        "played": "Onde já toquei", "about": "Sobre",
        "bio": "Sou João Pedro Solagna, o DJ SolG. Sou eclético nas músicas e, neste momento, estou mergulhando no que é a música eletrônica — e levando essa descoberta para cada set.",
        "said": "Quem já ouviu", "gallery": "Galeria", "from_sets": "Dos sets no YouTube",
        "more_photos": "Mais fotos no Instagram <a href=\"%s\" target=\"_blank\" rel=\"noopener\">@joaosolagna</a>." % INSTAGRAM,
        "gal": [("assets/eventos/sesteo-por-do-sol.jpg", "Sunset no Sesteo · Iomerê, SC", "Pôr do sol rosa sobre o Sesteo, com o letreiro aceso"),
                ("assets/eventos/sesteo-cabine.jpg", "Sunset no Sesteo · Iomerê, SC", "DJ SolG na cabine do Sesteo, sob um varal de luzes"),
                ("assets/eventos/sesteo-noite.jpg", "Sunset no Sesteo · Iomerê, SC", "O Sesteo iluminado à noite"),
                ("assets/eventos/sesteo-mesa.jpg", "Sunset no Sesteo · Iomerê, SC", "Mesa de som iluminada com a pista ao fundo"),
                ("assets/eventos/yuji-lago.jpg", "Sunset privado · Cabana Yuji, Frei Rogério, SC", "DJ SolG na Cabana Yuji, com o lago e as araucárias ao fundo"),
                ("assets/cover-sunset-sino-da-paz.jpg", "Sunset Sino da Paz · Frei Rogério, SC", "Cartaz do Sunset Sino da Paz"),
                ("assets/cover-plays-for-ziri.jpg", "Tech House All Night · Plays for Zirig", "Capa Tech House All Night do DJ SolG"),
                ("assets/adesivo-solg.webp", "Adesivo DJ SolG", "Adesivo neon do DJ SolG")],
        "quote": "Orçamento", "quote_lead": "Preencha e a mensagem chega pronta no meu WhatsApp. Eu respondo rapidinho.",
        "f": {"nome": "Seu nome", "data": "Data do evento", "cidade": "Cidade e local", "tipo": "Tipo de evento",
              "duracao": "Duração do set", "estilo": "Estilo de música", "som": "O local tem som (caixas)?",
              "convidados": "Número de convidados", "detalhes": "Conte mais sobre o evento",
              "cidade_ph": "Ex.: Frei Rogério, salão da comunidade", "detalhes_ph": "Horário, tema da festa, músicas que não podem faltar…",
              "conv_ph": "Ex.: 80"},
        "tipos": ["Aniversário", "Festa privada", "Casamento", "Formatura", "Bar ou clube", "Evento ao ar livre / sunset", "Evento de empresa", "Outro"],
        "duracoes": ["1 hora", "2 horas", "3 horas", "4 horas ou mais", "Ainda não sei"],
        "estilos": ["Tech House", "Afro House / Sunset", "Funk / Mega Funk", "Misturado (eletrônica + funk)", "Ainda não sei"],
        "sons": ["Sim, o local tem som", "Não tem som", "Não sei"],
        "choose": "Escolha…", "send_wa": "Enviar pelo WhatsApp", "send_mail": "Enviar por e-mail",
        "form_note": "Eu levo controladora, notebook, mesa e luzes. O som (caixas) fica por conta do local — se não tiver, me avise que a gente vê uma solução.",
        "booking": "Booking", "booking_lead": "Festas, clubes, eventos privados e aniversários.",
        "bring": "O que eu levo", "need": "O que preciso do local", "epk_btn": "Ver o press kit",
        "follow": "Siga o SolG", "listen_solg": "Ouvir o SolG", "now": "Tocando agora:", "close": "Fechar",
        "footer_epk": "Press kit", "visits": "visitas", "back": "← Voltar para o site", "watch_set": "Assista ao set",
        "set_pl": "Playlist do set", "set_pl_lead": "As músicas que fazem parte deste set, no Tidal.",
        "set_photos": "Fotos", "set_cta": "Quer esse clima na sua festa?", "set_cta_btn": "Pedir orçamento",
        "other_sets": "Outros sets", "tracklist": "Tracklist", "tl_lead": "As 23 faixas do set, em 4 fases. Clique no horário para pular para essa parte do vídeo.", "tl_play": "Ouvir a partir de",
        # press kit
        "epk_title": "Press kit — DJ SolG", "epk_save": "Salvar como PDF", "epk_site": "Ver o site",
        "epk_intro": "Tech House, Afro House e Funk para festas, sunsets e eventos.",
        "fact_name": "Nome", "fact_styles": "Estilos", "fact_set": "Formato", "fact_set_v": "Sets de 1 a 4 horas",
        "fact_contact": "Contato",
        "epk_bio": "Bio", "epk_sets": "Sets em vídeo", "epk_gear": "Equipamento que eu levo",
        "epk_rider": "Rider técnico (o que preciso do local)", "epk_nogear": "Não levo sistema de som (caixas/PA).",
        "epk_contact": "Contato e booking",
    },
    "en": {
        "lang": "en", "other": "pt", "other_label": "PT", "other_name": "Português",
        "nav": [("#eventos", "Events"), ("#sets", "Sets"), ("#playlists", "Playlists"), ("#sobre", "About"), ("#galeria", "Gallery")],
        "hire": "Book me", "title": "DJ SolG — Tech &amp; Afro House",
        "desc": "DJ SolG (João Pedro Solagna) — Tech House, Afro House and Funk DJ from Brazil. Sets, playlists, shows and booking.",
        "next": "Next show", "last": "Latest event", "recent": "Recent events", "recent_lead": "The latest sunsets, with photos and video from each night.", "maps": "View on map ↗", "private": "Private event", "live_at": "Live at", "sound_on": "Sound on", "sound_off": "Sound off", "hero_lead": "Tech House, Afro House and Funk DJ for sunsets, parties and events. I bring my own controller, lights and camera — all I need is the venue's sound system.", "watch": "Watch the sets", "quote_btn": "Get a quote",
        "sets_lead": "Hit play right here. New sets drop first on the YouTube channel.",
        "set_page": "Open the set page →", "event_page": "Event page ↗", "event_lead": "The promo page made for the event (in Portuguese).", "yt_title": "DJ SolG on YouTube", "yt_open": "Open the channel",
        "pl_lead": "SolG's selections on TIDAL. Click \"Listen here\" to open the player; non-subscribers hear 30-second previews.",
        "tracks": "tracks", "listen": "Listen here", "open_tidal": "Open in TIDAL ↗",
        "agenda": "Shows", "ended": "Past", "region": "Santa Catarina, Brazil", "see_event": "See event", "empty": "New dates coming soon. Follow <a href=\"%s\" target=\"_blank\" rel=\"noopener\">@joaosolagna</a> to hear first." % INSTAGRAM,
        "played": "Where I've played", "about": "About",
        "bio": "I'm João Pedro Solagna, aka DJ SolG. My taste in music is eclectic, and right now I'm diving deep into electronic music — and bringing that discovery into every set.",
        "said": "What people say", "gallery": "Gallery", "from_sets": "From the YouTube sets",
        "more_photos": "More photos on Instagram <a href=\"%s\" target=\"_blank\" rel=\"noopener\">@joaosolagna</a>." % INSTAGRAM,
        "gal": [("assets/eventos/sesteo-por-do-sol.jpg", "Sunset at Sesteo · Iomerê, Brazil", "Pink sunset over Sesteo with its sign lit"),
                ("assets/eventos/sesteo-cabine.jpg", "Sunset at Sesteo · Iomerê, Brazil", "DJ SolG in the booth at Sesteo under string lights"),
                ("assets/eventos/sesteo-noite.jpg", "Sunset at Sesteo · Iomerê, Brazil", "Sesteo lit up at night"),
                ("assets/eventos/sesteo-mesa.jpg", "Sunset at Sesteo · Iomerê, Brazil", "Lit-up mixer with the dance floor behind"),
                ("assets/eventos/yuji-lago.jpg", "Private sunset · Cabana Yuji, Frei Rogério, Brazil", "DJ SolG at Cabana Yuji with the lake and araucaria trees behind"),
                ("assets/cover-sunset-sino-da-paz.jpg", "Sunset at Sino da Paz · Frei Rogério, Brazil", "Sunset at Sino da Paz poster"),
                ("assets/cover-plays-for-ziri.jpg", "Tech House All Night · Plays for Zirig", "DJ SolG Tech House All Night cover"),
                ("assets/adesivo-solg.webp", "DJ SolG sticker", "DJ SolG neon sticker")],
        "quote": "Get a quote", "quote_lead": "Fill this in and the message lands ready in my WhatsApp. I reply fast.",
        "f": {"nome": "Your name", "data": "Event date", "cidade": "City and venue", "tipo": "Type of event",
              "duracao": "Set length", "estilo": "Music style", "som": "Does the venue have a sound system?",
              "convidados": "Number of guests", "detalhes": "Tell me more about the event",
              "cidade_ph": "e.g. Frei Rogério, community hall", "detalhes_ph": "Time, party theme, must-play tracks…",
              "conv_ph": "e.g. 80"},
        "tipos": ["Birthday", "Private party", "Wedding", "Graduation", "Bar or club", "Outdoor / sunset event", "Corporate event", "Other"],
        "duracoes": ["1 hour", "2 hours", "3 hours", "4 hours or more", "Not sure yet"],
        "estilos": ["Tech House", "Afro House / Sunset", "Funk / Mega Funk", "Mixed (electronic + funk)", "Not sure yet"],
        "sons": ["Yes, the venue has sound", "No sound system", "Not sure"],
        "choose": "Choose…", "send_wa": "Send via WhatsApp", "send_mail": "Send by e-mail",
        "form_note": "I bring the controller, laptop, table and lights. The sound system (speakers) is provided by the venue — if there isn't one, let me know and we'll sort it out.",
        "booking": "Booking", "booking_lead": "Parties, clubs, private events and birthdays.",
        "bring": "What I bring", "need": "What I need from the venue", "epk_btn": "View the press kit",
        "follow": "Follow SolG", "listen_solg": "Listen to SolG", "now": "Now playing:", "close": "Close",
        "footer_epk": "Press kit", "visits": "visits", "back": "← Back to the site", "watch_set": "Watch the set",
        "set_pl": "Set playlist", "set_pl_lead": "The tracks behind this set, on TIDAL.",
        "set_photos": "Photos", "set_cta": "Want this vibe at your party?", "set_cta_btn": "Get a quote",
        "other_sets": "Other sets", "tracklist": "Tracklist", "tl_lead": "All 23 tracks of the set, in 4 phases. Click a timestamp to jump to that part of the video.", "tl_play": "Play from",
        "epk_title": "Press kit — DJ SolG", "epk_save": "Save as PDF", "epk_site": "View the website",
        "epk_intro": "Tech House, Afro House and Funk for parties, sunsets and events.",
        "fact_name": "Name", "fact_styles": "Styles", "fact_set": "Format", "fact_set_v": "Sets from 1 to 4 hours",
        "fact_contact": "Contact",
        "epk_bio": "Bio", "epk_sets": "Video sets", "epk_gear": "Gear I bring",
        "epk_rider": "Technical rider (what I need from the venue)", "epk_nogear": "I don't bring a sound system (speakers/PA).",
        "epk_contact": "Contact and booking",
    },
}

ICON_PLAY = '<svg viewBox="0 0 24 24" fill="currentColor" aria-hidden="true"><path d="M7 4.5v15l12-7.5z"/></svg>'
ICON_YT = '<svg viewBox="0 0 24 24" fill="currentColor" aria-hidden="true"><path d="M23 7.2a3 3 0 0 0-2.1-2.1C19 4.6 12 4.6 12 4.6s-7 0-8.9.5A3 3 0 0 0 1 7.2 31 31 0 0 0 .5 12 31 31 0 0 0 1 16.8a3 3 0 0 0 2.1 2.1c1.9.5 8.9.5 8.9.5s7 0 8.9-.5a3 3 0 0 0 2.1-2.1 31 31 0 0 0 .5-4.8 31 31 0 0 0-.5-4.8zM9.8 15.1V8.9L15.6 12z"/></svg>'
ICON_IG = '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" aria-hidden="true"><rect x="3" y="3" width="18" height="18" rx="5"/><circle cx="12" cy="12" r="4"/><circle cx="17.5" cy="6.5" r="1" fill="currentColor"/></svg>'
ICON_MAIL = '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" aria-hidden="true"><rect x="3" y="5" width="18" height="14" rx="2"/><path d="m3 7 9 6 9-6"/></svg>'
ICON_WA = '<svg viewBox="0 0 24 24" fill="currentColor" aria-hidden="true"><path d="M12 2a10 10 0 0 0-8.6 15.1L2 22l5-1.3A10 10 0 1 0 12 2zm0 18.2a8.2 8.2 0 0 1-4.2-1.2l-.3-.2-3 .8.8-2.9-.2-.3A8.2 8.2 0 1 1 12 20.2zm4.5-6.1c-.2-.1-1.5-.7-1.7-.8s-.4-.1-.6.1-.6.8-.8 1-.3.2-.5.1a6.7 6.7 0 0 1-3.3-2.9c-.3-.4.3-.4.7-1.4.1-.2 0-.3 0-.5l-.8-1.8c-.2-.5-.4-.4-.6-.4h-.5a1 1 0 0 0-.7.3 3 3 0 0 0-.9 2.2 5.2 5.2 0 0 0 1.1 2.7 11.8 11.8 0 0 0 4.5 4c1.7.7 2.3.8 3.2.6a2.7 2.7 0 0 0 1.8-1.2 2.2 2.2 0 0 0 .1-1.3c0-.1-.2-.2-.5-.3z"/></svg>'


def esc(s):
    return html.escape(s, quote=True)


def lang_dir(lang):
    return "" if lang == "pt" else "en/"


def rel(depth):
    return "../" * depth


# ---------------------------------------------------------------- partes
def head(lang, title, desc, r):
    return f"""<!doctype html>
<html lang="{T[lang]['lang']}">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{title}</title>
<meta name="description" content="{esc(desc)}">
<meta property="og:title" content="{title}">
<meta property="og:description" content="{esc(desc)}">
<meta property="og:image" content="https://jaozao1337.github.io/djsolg/assets/og-image.jpg">
<meta property="og:type" content="website">
<meta name="theme-color" content="#0A0A0A">
<link rel="icon" type="image/png" href="{r}assets/favicon.png">
<link rel="apple-touch-icon" href="{r}assets/favicon.png">
<link rel="preconnect" href="https://fonts.googleapis.com">
<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link href="https://fonts.googleapis.com/css2?family=Syne:wght@600;700;800&family=Inter:wght@400;500;600&display=swap" rel="stylesheet">
<link rel="stylesheet" href="{r}assets/style.css">
<script data-goatcounter="{GOATCOUNTER}" async src="https://gc.zgo.at/count.js"></script>
</head>
<body>
"""


def header(lang, r, home, other_href, on_home):
    t = T[lang]
    pre = "" if on_home else home
    links = "\n".join(f'      <a href="{pre}{h}">{n}</a>' for h, n in t["nav"])
    return f"""<header>
  <nav class="nav" aria-label="Principal">
    <a class="brand" href="{home}#inicio" aria-label="DJ SolG"><img src="{r}assets/solg-mark.png" alt="">DJ SOLG</a>
    <div class="links">
{links}
      <a class="pill" href="{pre}#orcamento">{t['hire']}</a>
      <a class="lang" href="{other_href}" hreflang="{T[t['other']]['lang']}" lang="{T[t['other']]['lang']}" aria-label="{t['other_name']}">{t['other_label']}</a>
    </div>
  </nav>
</header>
"""


def footer(lang, r, home):
    t = T[lang]
    epk = home + "epk.html"
    return f"""<footer>
  <div class="wrap">
    <p><img src="{r}assets/solg-mark.png" alt=""><span>© <span id="ano">2026</span> DJ SolG · João Pedro Solagna</span></p>
    <p><span class="visits" data-visits hidden><svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" aria-hidden="true"><path d="M2 12s3.5-7 10-7 10 7 10 7-3.5 7-10 7S2 12 2 12z"/><circle cx="12" cy="12" r="3"/></svg><b></b> {t['visits']}</span><a href="{epk}">{t['footer_epk']}</a> · Tech &amp; Afro House</p>
  </div>
</footer>
<script src="{r}assets/site.js"></script>
</body>
</html>
"""


def yt_iframe(vid, title):
    return (f'<iframe src="https://www.youtube-nocookie.com/embed/{vid}" title="{esc(title)}" loading="lazy" '
            'allow="accelerometer; autoplay; clipboard-write; encrypted-media; gyroscope; picture-in-picture; web-share" '
            'referrerpolicy="strict-origin-when-cross-origin" allowfullscreen></iframe>')


def pl_card(lang, pid, r):
    t = T[lang]
    name, n, cover, dpt, den = PLAYLISTS[pid]
    desc = dpt if lang == "pt" else den
    alt = ("Capa da playlist " if lang == "pt" else "Cover of the playlist ") + name
    return f"""        <article class="pl" data-playlist="{pid}">
          <div class="pl-top">
            <img class="pl-cover" src="{r}assets/playlists/{cover}.jpg" alt="{esc(alt)}" loading="lazy" width="112" height="112">
            <div class="pl-body">
              <p class="pl-name">{name}</p>
              <p class="pl-meta">{n} {t['tracks']} · {desc}</p>
              <div class="pl-actions"><button type="button" class="btn btn-primary pl-play">{t['listen']}</button><a class="pl-link" href="https://tidal.com/playlist/{pid}" target="_blank" rel="noopener">{t['open_tidal']}</a></div>
            </div>
          </div>
          <div class="pl-embed"></div>
        </article>"""


def socials(lang):
    t = T[lang]
    return f"""    <div class="socials">
      <h3 style="font-size:22px;margin-bottom:4px">{t['follow']}</h3>
      <a class="social" href="{INSTAGRAM}" target="_blank" rel="noopener"><span>{ICON_IG}Instagram</span><small>@joaosolagna ↗</small></a>
      <a class="social" href="{YOUTUBE}" target="_blank" rel="noopener"><span>{ICON_YT}YouTube</span><small>@DJjSolG ↗</small></a>
      <a class="social" href="mailto:{EMAIL}"><span>{ICON_MAIL}E-mail</span><small>{EMAIL}</small></a>
    </div>"""


def options(items, choose):
    out = [f'<option value="">{choose}</option>']
    out += [f"<option>{esc(i)}</option>" for i in items]
    return "".join(out)


# ---------------------------------------------------------------- páginas
def page_index(lang):
    t = T[lang]
    r = rel(0 if lang == "pt" else 1)
    home = ""
    other = "en/" if lang == "pt" else "../"
    ev = EVENTS[0] if EVENTS else None
    last = PAST_EVENTS[0]
    out = [head(lang, t["title"], t["desc"], r), header(lang, r, home, other, True)]

    sets_html = []
    for s in SETS:
        sets_html.append(f"""      <article class="video">
        <div class="frame">{yt_iframe(s['video'], 'DJ SolG — ' + s['title'][lang])}</div>
        <div class="info">
          <p class="eyebrow">{s['eyebrow']}</p>
          <h3>{s['title'][lang]}</h3>
          <p class="meta">{s['meta'][lang]}</p>
          <p style="display:flex;flex-wrap:wrap;gap:0 20px"><a class="more" href="sets/{s['slug']}.html">{t['set_page']}</a>{(' <a class="more" href="' + s['event_url'] + '" target="_blank" rel="noopener">' + t['event_page'] + '</a>') if s.get('event_url') else ''}</p>
        </div>
      </article>""")

    groups = []
    for title, sub, ids in PL_GROUPS:
        cards = "\n".join(pl_card(lang, i, r) for i in ids)
        groups.append(f"""    <div class="pl-group">
      <h3>{title[lang]}</h3>
      <p class="pl-sub">{sub[lang]}</p>
      <div class="pl-grid">
{cards}
      </div>
    </div>""")

    events = "\n".join(f"""      <div class="event" data-date="{e['date']}">
        <p class="date">{e['show'] if lang == 'pt' else e['show'][3:] + '/' + e['show'][:2]}</p>
        <div><p class="name">{e['name']}</p><p class="place">{e['place']}</p></div>
      </div>""" for e in EVENTS)
    played = "\n".join(f"        <li>{p}</li>" for p in PLAYED[lang])
    past_list = [(pe["show"] if lang == "pt" else pe["show_en"], pe["name"][lang], pe["place"], "#eventos") for pe in PAST_EVENTS]
    past_list.append(("06/09" if lang == "pt" else "Sep 6", SETS[0]["title"][lang], "Monumento Sino da Paz · Frei Rogério, SC", "sets/" + SETS[0]["slug"] + ".html"))
    past_rows = "\n".join(f"""      <div class="event event-past">
        <p class="date">{d}</p>
        <div><p class="name">{n}</p><p class="place">{pl}</p></div>
        <span class="ended">{t['ended']}</span><a class="more" href="{href}">{t['see_event']} →</a>
      </div>""" for d, n, pl, href in past_list)
    genres = "\n".join(f'      <div class="genre"><b>{g}</b><span>{d[lang]}</span></div>' for g, d in GENRES)
    quotes_section = (f"""<section id="depoimentos">
  <div class="wrap pad">
    <h2 class="h2">{t['said']}</h2>
    <div class="quotes">
{chr(10).join(f'      <figure class="quote"><blockquote>“{q}”</blockquote><figcaption><b>{who}</b> · {rel_[lang]}</figcaption></figure>' for q, who, rel_ in TESTIMONIALS)}
    </div>
  </div>
</section>
""" if TESTIMONIALS else "")
    quotes = "\n".join(f"""      <figure class="quote"><blockquote>“{q}”</blockquote><figcaption><b>{who}</b> · {rel_[lang]}</figcaption></figure>"""
                       for q, who, rel_ in TESTIMONIALS)
    gal = "\n".join(f'      <figure><img src="{r}{src}" alt="{esc(alt)}" loading="lazy" width="900" height="900"><figcaption>{cap}</figcaption></figure>'
                    for src, cap, alt in t["gal"])
    thumbs = "\n".join(f'      <a class="thumb" href="sets/{s["slug"]}.html"><img src="https://i.ytimg.com/vi/{s["video"]}/hqdefault.jpg" alt="{esc(s["title"][lang])}" loading="lazy" width="480" height="360"><span>{s["title"][lang]}</span></a>'
                       for s in SETS)
    f = t["f"]
    bring = "".join(f"<li>{g}</li>" for g in GEAR[lang])
    need = "".join(f"<li>{g}</li>" for g in RIDER[lang])
    if ev:
        next_show = ev["show"] if lang == "pt" else ev["show"][3:] + "/" + ev["show"][:2]
        teaser = f'<a class="next" href="#agenda" data-event-teaser><span>{t["next"]}</span><b>{next_show}</b><span>{ev["name"]} · {ev["place"].split(" ·")[0]}</span></a>'
    else:
        teaser = f'<a class="next" href="#eventos"><span>{t["last"]}</span><b>{last["show"] if lang == "pt" else last["show_en"]}</b><span>{last["name"][lang]} · {last["place"].split(" · ")[-1]}</span></a>'

    recent = []
    for pe in PAST_EVENTS:
        date = pe["show"] if lang == "pt" else pe["show_en"]
        maps = f'<a class="more" href="{pe["maps"]}" target="_blank" rel="noopener">{t["maps"]}</a>' if pe["maps"] else ""
        media = ""
        if pe["video"] or pe["photos"]:
            parts = []
            if pe["video"]:
                parts.append(f'<video class="ev-video autoloop" src="{r}{pe["video"]}.mp4" poster="{r}{pe["video"]}.jpg" autoplay muted loop playsinline preload="metadata" aria-label="{esc(pe["name"][lang])}"></video>')
            for src, alt in pe["photos"]:
                parts.append(f'<img src="{r}{src}" alt="{esc(alt[lang])}" loading="lazy">')
            cls = " ev-media-2" if (len(pe["photos"]) == 2 or not pe["video"]) else ""
            media = f'<div class="ev-media{cls}">{"".join(parts)}</div>'
        badge = f'<span class="ev-badge">{t["private"]}</span>' if not pe["maps"] else ""
        reels = ""
        if pe.get("reels"):
            rr = "".join(f"""<figure class="reel"><video class="autoloop" src="{r}{v}.mp4" poster="{r}{v}.jpg" muted loop playsinline preload="none" aria-label="{esc(cap[lang])}"></video><button type="button" class="reel-sound" aria-pressed="false" data-on="{t['sound_on']}" data-off="{t['sound_off']}">{t['sound_on']}</button><figcaption>{cap[lang]}</figcaption></figure>""" for v, cap in pe["reels"])
            short = pe["place"].split(" · ")[0].replace(" Restaurante", "")
            reels = f"""      <div class="reels-wrap"><h3 class="reels-title">{t['live_at']} {short}</h3><div class="reels">{rr}</div></div>"""
        recent.append(f"""      <article class="ev{' ev-big' if media else ''}">
        {media}
        <div class="ev-info">
          <p class="ev-date">{date}</p>
          <h3>{pe['name'][lang]} {badge}</h3>
          <p class="ev-place">{pe['place']}</p>
          <p class="ev-about">{pe['about'][lang]}</p>
          {maps}
        </div>
      </article>
{reels}""")
    recent_html = "\n".join(recent)

    out.append(f"""
<main>
<section id="inicio" class="hero hero-split">
  <div class="wrap">
    <div class="hero-text">
      <p class="eyebrow">João Pedro Solagna · {t['region']}</p>
      <h1><img src="{r}assets/solg-logo-full.png" alt="DJ SolG — Tech &amp; Afro House" width="948" height="728"></h1>
      <p class="hero-lead">{t['hero_lead']}</p>
      {teaser}
      <div class="btns">
        <a class="btn btn-primary" href="#orcamento">{t['quote_btn']}</a>
        <a class="btn btn-ghost" href="#sets">{ICON_PLAY}{t['watch']}</a>
      </div>
    </div>
    <figure class="hero-photo"><video class="autoloop" src="{r}assets/eventos/sesteo-tocando-dia.mp4" poster="{r}assets/eventos/sesteo-tocando-dia.jpg" autoplay muted loop playsinline preload="auto" aria-label="{'DJ SolG tocando no Sesteo, com o vale ao fundo' if lang == 'pt' else 'DJ SolG playing at Sesteo with the valley behind'}"></video><figcaption>{last['name'][lang]} · {last['show'] if lang == 'pt' else last['show_en']}</figcaption></figure>
  </div>
</section>

<section id="eventos" class="alt">
  <div class="wrap pad">
    <h2 class="h2">{t['recent']}</h2>
    <p class="lead">{t['recent_lead']}</p>
    <div class="evs">
{recent_html}
    </div>
  </div>
</section>

<section id="sets">
  <div class="wrap pad">
    <h2 class="h2">Sets</h2>
    <p class="lead">{t['sets_lead']}</p>
    <div class="videos">
{chr(10).join(sets_html)}
    </div>
    <div class="yt">
      <div class="yt-left">
        <div class="yt-icon">{ICON_YT}</div>
        <div><h3>{t['yt_title']}</h3><p>youtube.com/@DJjSolG</p></div>
      </div>
      <a class="btn btn-primary" href="{YOUTUBE}" target="_blank" rel="noopener">{t['yt_open']}</a>
    </div>
  </div>
</section>

<section id="playlists" class="alt">
  <div class="wrap pad">
    <h2 class="h2">Playlists</h2>
    <p class="lead">{t['pl_lead']}</p>
{chr(10).join(groups)}
  </div>
</section>

<section id="agenda">
  <div class="wrap pad">
    <h2 class="h2">{t['agenda']}</h2>
    <div class="events">
{events}
      <p class="empty"{' style="display:block"' if not EVENTS else ''}>{t['empty']}</p>
{past_rows}
    </div>
    <div class="played">
      <h3>{t['played']}</h3>
      <ul>
{played}
      </ul>
    </div>
  </div>
</section>

<section id="sobre" class="alt">
  <div class="wrap pad about">
    <div>
      <h2 class="h2">{t['about']}</h2>
      <p class="bio">{t['bio']}</p>
    </div>
    <div class="genres">
{genres}
    </div>
  </div>
</section>

{quotes_section}
<section id="galeria">
  <div class="wrap pad">
    <h2 class="h2">{t['gallery']}</h2>
    <div class="gallery">
{gal}
    </div>
    <h3 style="font-size:22px;margin-top:40px">{t['from_sets']}</h3>
    <div class="thumbs">
{thumbs}
    </div>
    <p style="margin-top:18px;color:var(--muted)">{t['more_photos']}</p>
  </div>
</section>

<section id="orcamento" class="alt">
  <div class="wrap pad">
    <h2 class="h2">{t['quote']}</h2>
    <p class="lead">{t['quote_lead']}</p>
    <form id="quote-form" class="quote-form" novalidate>
      <div class="field"><label for="f-nome">{f['nome']} *</label><input id="f-nome" name="nome" autocomplete="name" required></div>
      <div class="field"><label for="f-data">{f['data']} *</label><input id="f-data" name="data" type="date" required></div>
      <div class="field full"><label for="f-cidade">{f['cidade']} *</label><input id="f-cidade" name="cidade" placeholder="{esc(f['cidade_ph'])}" required></div>
      <div class="field"><label for="f-tipo">{f['tipo']}</label><select id="f-tipo" name="tipo">{options(t['tipos'], t['choose'])}</select></div>
      <div class="field"><label for="f-duracao">{f['duracao']}</label><select id="f-duracao" name="duracao">{options(t['duracoes'], t['choose'])}</select></div>
      <div class="field"><label for="f-estilo">{f['estilo']}</label><select id="f-estilo" name="estilo">{options(t['estilos'], t['choose'])}</select></div>
      <div class="field"><label for="f-som">{f['som']}</label><select id="f-som" name="som">{options(t['sons'], t['choose'])}</select></div>
      <div class="field"><label for="f-convidados">{f['convidados']}</label><input id="f-convidados" name="convidados" inputmode="numeric" placeholder="{esc(f['conv_ph'])}"></div>
      <div class="field full"><label for="f-detalhes">{f['detalhes']}</label><textarea id="f-detalhes" name="detalhes" placeholder="{esc(f['detalhes_ph'])}"></textarea></div>
      <p class="form-error" role="alert"></p>
      <div class="form-actions">
        <button type="submit" class="btn btn-primary">{ICON_WA}{t['send_wa']}</button>
        <button type="button" class="btn btn-ghost" data-send-email>{t['send_mail']}</button>
      </div>
      <p class="form-note">{t['form_note']}</p>
    </form>
  </div>
</section>

<section id="contato">
  <div class="wrap pad">
    <div class="contact">
      <div>
        <h2 class="h2">{t['booking']}</h2>
        <p class="lead">{t['booking_lead']}</p>
        <a class="mail" href="mailto:{EMAIL}">{EMAIL}</a>
        <div class="btns" style="margin-top:22px">
          <a class="btn btn-primary" href="{WHATS_LINK}" target="_blank" rel="noopener">{ICON_WA}WhatsApp {WHATS_SHOW}</a>
          <a class="btn btn-ghost" href="epk.html">{t['epk_btn']}</a>
        </div>
      </div>
{socials(lang)}
    </div>
    <div class="rider">
      <div class="rider-box"><h3>{t['bring']}</h3><ul>{bring}</ul></div>
      <div class="rider-box"><h3>{t['need']}</h3><ul>{need}</ul></div>
    </div>
  </div>
</section>
</main>

<div class="fp" data-video="{PLAYER_VIDEO}">
  <div class="fp-panel" role="region" aria-label="{t['listen_solg']}">
    <div class="fp-head"><span>{t['now']} <b>{SETS[0]['title'][lang]}</b></span><button type="button" class="fp-close btn-ghost" style="background:none;border:0;color:var(--soft);cursor:pointer;font:inherit;min-height:32px">{t['close']} ✕</button></div>
    <div class="fp-frame"></div>
  </div>
  <button type="button" class="fp-btn" aria-expanded="false">{ICON_PLAY}{t['listen_solg']}</button>
</div>
""")
    out.append(footer(lang, r, home))
    return "".join(out)


def page_set(lang, s):
    t = T[lang]
    depth = 1 if lang == "pt" else 2
    r = rel(depth)
    home = "../"
    other = ("../en/sets/" if lang == "pt" else "../../sets/") + s["slug"] + ".html"
    title = f"{s['title'][lang]} — DJ SolG"
    out = [head(lang, title, s["about"][lang], r), header(lang, r, home, other, False)]
    tags = "".join(f"<span>{x}</span>" for x in s["tags"][lang])
    cards = "\n".join(pl_card(lang, i, r) for i in s["playlists"])
    cover_html = (f'<img class="set-cover" src="{r}{s["cover"]}" alt="{esc(s["title"][lang])}" loading="lazy" width="480" height="480">'
                  if s.get("cover") else "")
    photos_html = (f"""      <h2 class="h2">{t['set_photos']}</h2>
      <div class="set-photos">
        <a class="thumb" href="https://www.youtube.com/watch?v={s['video']}" target="_blank" rel="noopener"><img src="https://i.ytimg.com/vi/{s['video']}/hqdefault.jpg" alt="{esc(s['title'][lang])}" loading="lazy" width="480" height="360"><span>YouTube ↗</span></a>
        {cover_html}
      </div>""" if s.get("cover") else f"""      <h2 class="h2">{t['about']}</h2>""")
    pl_col = (f"""    <div>
      <h2 class="h2">{t['set_pl']}</h2>
      <p class="lead">{t['set_pl_lead']}</p>
      <div class="pl-grid" style="grid-template-columns:1fr">
{cards}
      </div>
    </div>""" if s["playlists"] else "")
    others = "\n".join(f'      <a class="thumb" href="{o["slug"]}.html"><img src="https://i.ytimg.com/vi/{o["video"]}/hqdefault.jpg" alt="{esc(o["title"][lang])}" loading="lazy" width="480" height="360"><span>{o["title"][lang]}</span></a>'
                       for o in SETS if o is not s)
    tl_html = ""
    if s.get("tracklist"):
        n = 0
        phases = []
        for ph in s["tracklist"]:
            items = []
            for tr in ph["tracks"]:
                n += 1
                items.append(f'<li><span class="tl-n">{n:02d}</span>{tr}</li>')
            rng = ph["range"][lang] if isinstance(ph["range"], dict) else ph["range"]
            if ph["start"] is None:
                time_el = f'<span class="tl-time tl-label">{rng}</span>'
            else:
                time_el = f'<button type="button" class="tl-time" data-start="{ph["start"]}" aria-label="{t["tl_play"]} {rng.split(" ")[0]}">{ICON_PLAY}{rng}</button>'
            phases.append(f"""      <div class="tl-phase" style="--ph:{ph['color']}">
        <div class="tl-head">
          {time_el}
          <div><h3>{ph['name'][lang]}</h3><p>{ph['mood'][lang]}</p></div>
        </div>
        <ol class="tl-list">{''.join(items)}</ol>
      </div>""")
        tl_html = f"""
<section id="tracklist" class="alt">
  <div class="wrap pad">
    <h2 class="h2">{t['tracklist']}</h2>
    <p class="lead">{s.get('tl_lead', {}).get(lang, t['tl_lead'])}</p>
    <div class="tl">
{chr(10).join(phases)}
    </div>
  </div>
</section>
"""
    out.append(f"""
<main>
<section class="set-hero" style="border-top:0">
  <div class="wrap">
    <a class="back" href="{home}#sets">{t['back']}</a>
    <p class="eyebrow">{s['eyebrow']}</p>
    <h1 class="set-title">{s['title'][lang]}</h1>
    <div class="set-meta">{tags}</div>
    {('<p style="margin-top:18px"><a class="btn btn-ghost" href="' + s['event_url'] + '" target="_blank" rel="noopener" title="' + t['event_lead'] + '">' + t['event_page'] + '</a></p>') if s.get('event_url') else ''}
    <div class="set-video" data-video="{s['video']}">{yt_iframe(s['video'], 'DJ SolG — ' + s['title'][lang])}</div>
  </div>
</section>
{tl_html}
<section>
  <div class="wrap pad set-cols">
    <div>
{photos_html}
      <p class="bio" style="{'margin-top:24px;' if s.get('cover') else ''}color:var(--soft)">{s['about'][lang]}</p>
    </div>
{pl_col}
  </div>
</section>

<section class="alt">
  <div class="wrap pad">
    <h2 class="h2">{t['set_cta']}</h2>
    <div class="btns" style="margin-top:16px">
      <a class="btn btn-primary" href="{home}#orcamento">{t['set_cta_btn']}</a>
      <a class="btn btn-ghost" href="{WHATS_LINK}" target="_blank" rel="noopener">WhatsApp {WHATS_SHOW}</a>
    </div>
    <h3 style="font-size:22px;margin-top:48px">{t['other_sets']}</h3>
    <div class="thumbs">
{others}
    </div>
  </div>
</section>
</main>
""")
    out.append(footer(lang, r, home))
    return "".join(out)


def page_epk(lang):
    t = T[lang]
    r = rel(0 if lang == "pt" else 1)
    home = ""
    other = "en/epk.html" if lang == "pt" else "../epk.html"
    out = [head(lang, t["epk_title"], t["epk_intro"], r), header(lang, r, "./", other, False)]
    styles = ", ".join(g for g, _ in GENRES)
    sets = "".join(f'<li><b>{s["title"][lang]}</b> ({s["meta"][lang]}) — <a href="https://youtu.be/{s["video"]}">youtu.be/{s["video"]}</a></li>' for s in SETS)
    played = "".join(f"<li>{p}</li>" for p in PLAYED[lang])
    gear = "".join(f"<li>{g}</li>" for g in GEAR[lang])
    rider = "".join(f"<li>{g}</li>" for g in RIDER[lang])
    quotes = "".join(f"<li>“{q}” — <b>{w}</b> ({rr[lang]})</li>" for q, w, rr in TESTIMONIALS)
    out.append(f"""
<main class="wrap">
  <div class="epk-top">
    <img class="logo-print" src="{r}assets/solg-logo-full.png" alt="DJ SolG — Tech &amp; Afro House" width="948" height="728">
    <div>
      <p class="eyebrow">Press kit · EPK</p>
      <h1 style="font-size:clamp(40px,6vw,64px);margin:8px 0 10px">DJ SolG</h1>
      <p class="lead">{t['epk_intro']}</p>
      <div class="btns no-print" style="margin-top:20px">
        <button type="button" class="btn btn-primary print-btn" data-print>{t['epk_save']}</button>
        <a class="btn btn-ghost" href="{home or './'}">{t['epk_site']}</a>
      </div>
      <div class="facts">
        <div class="fact"><small>{t['fact_name']}</small><b>João Pedro Solagna</b></div>
        <div class="fact"><small>{t['fact_styles']}</small><b>Tech House · Afro House · Funk</b></div>
        <div class="fact"><small>{t['fact_set']}</small><b>{t['fact_set_v']}</b></div>
        <div class="fact"><small>{t['fact_contact']}</small><b>{WHATS_SHOW}</b></div>
      </div>
    </div>
  </div>

  <div class="epk-photos">
    <img src="{r}assets/eventos/sesteo-por-do-sol.jpg" alt="{esc(PAST_EVENTS[0]['photos'][0][1][lang])}" loading="lazy">
    <img src="{r}assets/eventos/sesteo-cabine.jpg" alt="{esc(PAST_EVENTS[0]['photos'][3][1][lang])}" loading="lazy">
    <img src="{r}assets/eventos/sesteo-pista-noite.jpg" alt="{esc(PAST_EVENTS[0]['photos'][2][1][lang])}" loading="lazy">
  </div>
  <section class="epk-sec"><h2>{t['epk_bio']}</h2><p class="bio" style="color:var(--soft)">{t['bio']}</p>
    <p style="margin-top:12px;color:var(--muted)">{styles}</p></section>
  <section class="epk-sec"><h2>{t['epk_sets']}</h2><ul class="epk-list">{sets}</ul>
    <p style="margin-top:10px">YouTube: <a href="{YOUTUBE}">youtube.com/@DJjSolG</a></p></section>
  <section class="epk-sec"><h2>{t['played']}</h2><ul class="epk-list">{played}</ul></section>
{('  <section class="epk-sec"><h2>' + t['said'] + '</h2><ul class="epk-list">' + quotes + '</ul></section>' + chr(10)) if TESTIMONIALS else ''}  <section class="epk-sec"><h2>{t['epk_gear']}</h2><ul class="epk-list">{gear}</ul>
    <p style="margin-top:10px;color:var(--muted)">{t['epk_nogear']}</p></section>
  <section class="epk-sec"><h2>{t['epk_rider']}</h2><ul class="epk-list">{rider}</ul></section>
  <section class="epk-sec"><h2>{t['epk_contact']}</h2>
    <ul class="epk-list">
      <li>WhatsApp: <a href="{WHATS_LINK}">{WHATS_SHOW}</a></li>
      <li>E-mail: <a href="mailto:{EMAIL}">{EMAIL}</a></li>
      <li>Instagram: <a href="{INSTAGRAM}">@joaosolagna</a></li>
      <li>Site: <a href="https://jaozao1337.github.io/djsolg/">jaozao1337.github.io/djsolg</a></li>
    </ul></section>
</main>
""")
    out.append(footer(lang, r, "./" if lang == "pt" else "./"))
    return "".join(out)


def write(path, content):
    full = os.path.join(ROOT, path)
    os.makedirs(os.path.dirname(full), exist_ok=True)
    with open(full, "w", encoding="utf-8") as fh:
        fh.write(content)
    print("ok", path)


if __name__ == "__main__":
    for lang in ("pt", "en"):
        d = lang_dir(lang)
        write(d + "index.html", page_index(lang))
        write(d + "epk.html", page_epk(lang))
        for s in SETS:
            write(d + "sets/" + s["slug"] + ".html", page_set(lang, s))
