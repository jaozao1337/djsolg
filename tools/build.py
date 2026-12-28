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
            {"start": 0, "range": "00:00 a 30:00", "color": "#5B8CFF",
             "name": {"pt": "Fase 1 · Aquecimento", "en": "Phase 1 · Warm-up"},
             "mood": {"pt": "Vibe profunda", "en": "Deep vibes"},
             "tracks": ["&ME - The Rapture Pt.III", "Masšh, Adam Port - All I Got", "Moderat - More Love (Rampa &ME Remix)",
                        "Marten Lou - My Love for You", "Ankhoï - THE FUTURE", "Sébastien Léger - Lanarka"]},
            {"start": 1800, "range": "30:00 a 60:00", "color": "#F0B45A",
             "name": {"pt": "Fase 2 · Groove", "en": "Phase 2 · Groove"},
             "mood": {"pt": "O sol caindo, a galera dançando", "en": "Sun going down, crowd dancing"},
             "tracks": ["Origins - Sweet Love", "Luedji Luna, Maz - Banho de Folhas (Maz Remix)", "Rampa - Les Gout",
                        "Adam Port - Move", "HUGEL - Patadas de Ahogado (Rework)", "Empire Of The Sun - Walking On A Dream (BLOND:ISH Remix)"]},
            {"start": 3600, "range": "60:00 a 90:00", "color": "#FF6B5B",
             "name": {"pt": "Fase 3 · Peak Time", "en": "Phase 3 · Peak Time"},
             "mood": {"pt": "Luzes ligadas, pista quente", "en": "Lights on, floor on fire"},
             "tracks": ["Disclosure - You &amp; Me (Rivo Remix)", "The Temper Trap - Sweet Disposition (VXSION Remix)",
                        "CamelPhat - Cola (Club Mix)", "Warner Case - Summer on the Inside", "Carlita - Mind Off",
                        "Tonic Walter - SIGN", "RÜFÜS DU SOL - On My Knees (Original Mix)"]},
            {"start": 5400, "range": "90:00 a 120:00", "color": "#B98CFF",
             "name": {"pt": "Fase 4 · Grand Finale", "en": "Phase 4 · Grand Finale"},
             "mood": {"pt": "Épico e emocionante", "en": "Epic and emotional"},
             "tracks": ["WhoMadeWho - Heartless (Alex Wann Remix)", "Jan Blomqvist - The Space In Between (Ben Böhmer Remix)",
                        "RÜFÜS DU SOL - Innerbloom", "ODESZA - The Last Goodbye"]},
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
            {"start": None, "range": {"pt": "Faixas 01 a 11", "en": "Tracks 01 to 11"}, "color": "#B8E04A",
             "name": {"pt": "Abertura · Tech House", "en": "Opening · Tech House"},
             "mood": {"pt": "Groove para esquentar", "en": "Groove to warm up"},
             "tracks": ["Bruno Furlan - Bongoloco (Extended)", "DJ LP - SUBMUNDO ONE MORE TIME", "Slow Sense - Mete Bala", "Eddy M - Naquele Pique", "DJ SHUA - House de Vagabundo", "Beltran - Tira A Roupa", "ENNE (BR) - No Rio", "MU540 - Vou Te Comer Doidão", "SEVEK - Assim", "PAWSA - Rendezvous", "Amine Edge - De Kenner"]},
            {"start": None, "range": {"pt": "Faixas 12 a 26", "en": "Tracks 12 to 26"}, "color": "#F0B45A",
             "name": {"pt": "Mega Funk", "en": "Mega Funk"},
             "mood": {"pt": "A pista começa a pular", "en": "The floor starts jumping"},
             "tracks": ["DJ Garcia - Mega Funk Bla Bla Bla", "mc buraga - UMA VEZ E TCHAU (feat. Mc Amandinha Zs)", "Dj Godí - MEGA FUNK DON JUAN", "DJ MUCA - MEGA DESANDE RETRÔ", "XHAKINHA - MEGA FUNK XHAKINHA PAGANDO DE MÁQUINA", "DJ Rodriz - MEGA PROCEDIMENTO DA CASA", "Dj Riquelmi - Ritmo Lilly Wood-mega funk", "DJ Holanda - SENTA SENTA (ANOS 2000)", "Dj Guilherme Borges - Ela Da Palinha", "DJ KELVEN SC - MEGA FUNK VERDE CABULOSO", "DJ Valle - MEGA U CAN'T TOUCH THIS", "DJ ZATELLI - MEGA MACETADA NAS DO JOB", "Kaue MC - Pique Anos 80", "Dj Brenno Paixão - Calor Tropical", "MC BN - Montagem Atari Mistery - Balança o Pepeitin"]},
            {"start": None, "range": {"pt": "Faixas 27 a 40", "en": "Tracks 27 to 40"}, "color": "#5B8CFF",
             "name": {"pt": "Eletrofunk", "en": "Eletrofunk"},
             "mood": {"pt": "Medleys e eletrofunk", "en": "Medleys and eletrofunk"},
             "tracks": ["Vinícius Santos - Agora Eu Vou Chama No Pumba - Vincius Santos, Felipe Original", "DJ HUNCHER - SE CONCENTRA ELETROFUNK", "Prexeco - ELA VÊ NOIS PASSANDO - NADIR NETTO, MC VITINHO AVASSALADOR", "CØRLEØNE - MEDLEY DO ADULTÉRIO", "murilo - EletroFunk - BOTA COM VONTADE", "Nadir Netto - SOLTEIRO EU VIM - NADIR NETTO, DJ RAYAN, MC TETEU", "Nadir Netto - EI MOTO TAXI - NADIR NETTO, DJ NETIM, MC Monik do Pix (ELETROFUNK)", "Nadir Netto - TOMA TRA TRA TRA - NADIR NETTO, DJ FOX, MC GW", "Lucas Nascimento - VEM CA PRA ME DAR ELETROFUNK (Dj Fonseca062)", "Prexeco - ELETROFUNK EU GOSTO DO BOLOLO - MC THAIZINHA, NADIR NETTO &amp; BRENDOW", "Brendow - Medley Brendow - (Mc’s Pedrinho, Magrinho, Larissa) v2", "DJ Huncher - LOST ELETROFUNK", "DJ MITO - Penelope Charmosa Vip Eletrofunk - DJ Mito &amp; Boladin 211 (Edit)", "Prexeco - ELETROFUNK SOCANDO FORTE - DJ SKIETER"]},
            {"start": None, "range": {"pt": "Faixas 41 a 63", "en": "Tracks 41 to 63"}, "color": "#FF5BA8",
             "name": {"pt": "Submundo &amp; Mandelão", "en": "Submundo &amp; Mandelão"},
             "mood": {"pt": "O baile no talo até o fim", "en": "Full-on baile until the end"},
             "tracks": ["Bezerra Da Silva - A Semente", "acltws - DJ RCS e DJ OREIA 074 - TACO NAS PIRANHA DA ZONA SUL (Slowed Reverb)", "DJ Cali - BRUXARIA YOU WILL SEE", "DJ John Saucer - BINGO LOUCO", "DJ Japão - ULTRA TURN DOWN", "JC NO BEAT - Fein Submundo", "Mc Morena - MTG TAPA NA CARA", "caiohot - AGRESSIVO DO NIRVANA", "DJ GP da ZL - FAIXA 02 - Orquestra Subverso (GP DA ZL) - Mc Santt", "Jhow - Baile Eletrônico", "DJ GP da ZL - FAIXA 03 - Beat Sintético (GP DA ZL) - MC DU JOB", "Dj GBR - SOCA SOCA DO SUBMUNDO (FUNK VERSION)", "HANAI - HANAI, COSTA - MIMOSA 8000", "Smu - Xereca Fenomenal", "Novin Yarp - Novin Yarp, petrus.wav Kevo - NA ONDA DA BOLHA", "DJ Ramonstro - BERIMBAU S4MU3L R0S4", "Chancel DJ - VAI SENTAR PRA TROPA", "DJ Akhenaton - BOCA DE PELO DO SUBMUNDO ( DJ AKHENATON X DJ BLACKZILLA )", "DJ Blakes - SICKO MANDELÃO (Live Version DJ Blakes)", "MC Marlon PH - FUMA DO KUNK 2 DJ Arana, MC Marlon PH e KN de Vila Velha", "shonci - CHEGOU 3", "GP DA ZL - Sorte", "DJ Blakes - Sensação Termica"]},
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
    ("Tech House", {"pt": "124 a 128 BPM · pista quente", "en": "124 a 128 BPM · peak groove"}),
    ("Afro House", {"pt": "118 a 124 BPM · percussão e groove", "en": "118 a 124 BPM · percussion and groove"}),
    ("Organic House", {"pt": "110 a 120 BPM · pôr do sol", "en": "110 a 120 BPM · sunset"}),
    ("Melodic Techno", {"pt": "122 a 128 BPM · emoção e pico", "en": "122 a 128 BPM · emotion and peak"}),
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
           "Sistema de som do local (caixas/PA) com entrada para a controladora , eu levo os cabos"],
    "en": ["Power outlets near the booth (for the laptop and lights)",
           "The venue's sound system (speakers/PA) with an input for the controller , I bring the cables"],
}


# ---------------------------------------------------------------- textos revistos
# Regras: nada de travessão; frases diretas; cada título diz o que a seção tem.

PAST_EVENTS[0]["about"] = {
    "pt": "Sunset no restaurante Sesteo, em Iomerê. Toquei do fim da tarde até a noite, numa cabine sob o telhado de madeira.",
    "en": "Sunset at Sesteo restaurant in Iomerê. I played from late afternoon into the night, in a booth under the wooden roof.",
}
PAST_EVENTS[1]["about"] = {
    "pt": "Sunset fechado para convidados na Cabana Yuji, em Frei Rogério, com vista para o lago.",
    "en": "Invite-only sunset at Cabana Yuji in Frei Rogério, overlooking the lake.",
}
SETS[0]["about"] = {
    "pt": "Set ao pôr do sol no Monumento Sino da Paz, em Frei Rogério. Afro house, deep house e vocal house, em duas horas.",
    "en": "Sunset set at the Sino da Paz monument in Frei Rogério. Two hours of afro house, deep house and vocal house.",
}
SETS[1]["about"] = {
    "pt": "Set gravado ao vivo numa festa privada no Zirig. Abre com tech house e segue com mega funk, eletrofunk e submundo.",
    "en": "Recorded live at a private party at Zirig. It opens with tech house and moves into mega funk, eletrofunk and submundo.",
}
SETS[0]["meta"] = {"pt": "06/09 · Frei Rogério, SC · Afro, deep e vocal house", "en": "Sep 6 · Frei Rogério, SC · Afro, deep and vocal house"}
SETS[1]["meta"] = {"pt": "Evento privado · Zirig · Tech house e funk", "en": "Private event · Zirig · Tech house and funk"}

GEAR = {
    "pt": ["Controladora Pioneer DJ DDJ-FLX2", "Notebook com software de DJ", "Mesa alta para a cabine",
           "Cabos de áudio e energia", "Iluminação: 2 bastões de LED e 1 bastão de luz JBL", "Tripé e câmera para gravar o set"],
    "en": ["Pioneer DJ DDJ-FLX2 controller", "Laptop with DJ software", "Tall DJ table",
           "Audio and power cables", "Lighting: 2 LED bars and 1 JBL light stick", "Tripod and camera to record the set"],
}
RIDER = {
    "pt": ["Tomadas perto da cabine, para o notebook e as luzes",
           "Som do local (caixas ou PA) com entrada para a controladora. Os cabos eu levo."],
    "en": ["Power outlets near the booth, for the laptop and lights",
           "The venue's sound system (speakers or PA) with an input for the controller. I bring the cables."],
}

GALLERY = [  # fotos reais, na ordem em que aparecem
    ("assets/eventos/sesteo-por-do-sol.jpg", 0, 0),
    ("assets/eventos/sesteo-cabine.jpg", 0, 3),
    ("assets/eventos/yuji-lago.jpg", 1, 0),
]

T = {
    "pt": {
        "lang": "pt-BR", "other": "en", "other_label": "EN", "other_name": "English",
        "nav": [("#agenda", "Agenda"), ("#sets", "Sets"), ("#fotos", "Fotos"), ("#contato", "Contato")],
        "title": "DJ SolG · Tech house, afro house e funk em Santa Catarina",
        "desc": "DJ SolG (João Pedro Solagna). Tech house, afro house e funk para sunsets, festas e eventos privados em Santa Catarina.",
        "region": "Santa Catarina",
        "hero": "DJ de tech house, afro house e funk. Toco em sunsets, festas e eventos privados.",
        "hire": "Contratar pelo WhatsApp", "see_sets": "Ver os sets",
        "agenda": "Agenda", "no_dates": "Nenhuma data marcada no momento.", "ended": "Encerrado",
        "also": "Também toquei num evento privado no Zirig.",
        "sets": "Sets", "tracklist": "Tracklist", "channel": "Canal no YouTube",
        "photos": "Fotos", "sound_on": "Ligar som", "sound_off": "Tirar som",
        "playlists": "Playlists no Tidal", "tracks": "faixas",
        "about": "Sobre",
        "bio": "Sou João Pedro Solagna, o DJ SolG. Toco tech house e afro house em sunsets e festas em Santa Catarina, e funk quando a festa pede. Já toquei no Sesteo, em Iomerê, na Cabana Yuji e no Monumento Sino da Paz, em Frei Rogério.",
        "contact": "Contato",
        "contact_lead": "Para contratar, mande a data, a cidade e o tipo de evento. Respondo pelo WhatsApp.",
        "gear_line": "Levo controladora, notebook, mesa e luz. O local fornece o som.",
        "press": "Press kit", "wa_text": "Olá, DJ SolG. Quero falar sobre um evento.",
        "back": "Voltar ao site", "play_from": "Ouvir a partir de", "set_tl_lead": "Toque no horário para pular o vídeo até essa parte.",
        "other_sets": "Outros sets",
        # press kit
        "epk_title": "Press kit · DJ SolG", "epk_save": "Salvar em PDF",
        "epk_styles": "Estilos", "epk_styles_v": "Tech house, afro house e funk", "epk_format": "Formato", "epk_format_v": "Sets de 1 a 4 horas",
        "epk_region": "Região", "epk_videos": "Sets em vídeo", "epk_played": "Onde já toquei",
        "epk_gear": "Equipamento que levo", "epk_rider": "O que preciso do local", "epk_nosound": "Não levo caixas de som.",
    },
    "en": {
        "lang": "en", "other": "pt", "other_label": "PT", "other_name": "Português",
        "nav": [("#agenda", "Shows"), ("#sets", "Sets"), ("#fotos", "Photos"), ("#contato", "Contact")],
        "title": "DJ SolG · Tech house, afro house and funk in Santa Catarina, Brazil",
        "desc": "DJ SolG (João Pedro Solagna). Tech house, afro house and funk for sunsets, parties and private events in Santa Catarina, Brazil.",
        "region": "Santa Catarina, Brazil",
        "hero": "Tech house, afro house and funk DJ. I play sunsets, parties and private events.",
        "hire": "Book on WhatsApp", "see_sets": "Watch the sets",
        "agenda": "Shows", "no_dates": "No upcoming dates right now.", "ended": "Past",
        "also": "I also played a private event at Zirig.",
        "sets": "Sets", "tracklist": "Tracklist", "channel": "YouTube channel",
        "photos": "Photos", "sound_on": "Sound on", "sound_off": "Sound off",
        "playlists": "Playlists on TIDAL", "tracks": "tracks",
        "about": "About",
        "bio": "I'm João Pedro Solagna, aka DJ SolG. I play tech house and afro house at sunsets and parties in Santa Catarina, Brazil, and funk when the party calls for it. I've played at Sesteo in Iomerê, at Cabana Yuji and at the Sino da Paz monument in Frei Rogério.",
        "contact": "Contact",
        "contact_lead": "To book me, send the date, the city and the type of event. I reply on WhatsApp.",
        "gear_line": "I bring the controller, laptop, table and lights. The venue provides the sound system.",
        "press": "Press kit", "wa_text": "Hi DJ SolG, I'd like to talk about an event.",
        "back": "Back to the site", "play_from": "Play from", "set_tl_lead": "Tap a timestamp to jump to that part of the video.",
        "other_sets": "Other sets",
        "epk_title": "Press kit · DJ SolG", "epk_save": "Save as PDF",
        "epk_styles": "Styles", "epk_styles_v": "Tech house, afro house and funk", "epk_format": "Format", "epk_format_v": "Sets from 1 to 4 hours",
        "epk_region": "Region", "epk_videos": "Video sets", "epk_played": "Where I've played",
        "epk_gear": "Gear I bring", "epk_rider": "What I need from the venue", "epk_nosound": "I don't bring speakers.",
    },
}

from urllib.parse import quote


def _ver():
    """Muda quando o estilo ou o script mudam, para o celular não usar versão antiga em cache."""
    import hashlib
    h = hashlib.md5()
    for f in ("style.css", "site.js"):
        with open(os.path.join(ROOT, "assets", f), "rb") as fh:
            h.update(fh.read())
    return h.hexdigest()[:8]


VER = _ver()


def esc(s):
    return html.escape(s, quote=True)


def rel(depth):
    return "../" * depth


def wa(lang):
    return WHATS_LINK + "?text=" + quote(T[lang]["wa_text"])


def head(lang, title, desc, r):
    return f"""<!doctype html>
<html lang="{T[lang]['lang']}">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{esc(title)}</title>
<meta name="description" content="{esc(desc)}">
<meta property="og:title" content="{esc(title)}">
<meta property="og:description" content="{esc(desc)}">
<meta property="og:image" content="https://jaozao1337.github.io/djsolg/assets/og-image.jpg">
<meta property="og:type" content="website">
<meta name="theme-color" content="#0C0C0B">
<link rel="icon" type="image/png" href="{r}assets/favicon.png">
<link rel="apple-touch-icon" href="{r}assets/favicon.png">
<link rel="preconnect" href="https://fonts.googleapis.com">
<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link href="https://fonts.googleapis.com/css2?family=Archivo:wdth,wght@62..125,400..800&display=swap" rel="stylesheet">
<link rel="stylesheet" href="{r}assets/style.css?v={VER}">
<script data-goatcounter="{GOATCOUNTER}" async src="https://gc.zgo.at/count.js"></script>
</head>
<body>
"""


def header(lang, r, home, other_href):
    t = T[lang]
    links = "".join(f'<a href="{home}{h}">{n}</a>' for h, n in t["nav"])
    o = T[t["other"]]
    return f"""<header class="top">
  <div class="wrap top__in">
    <a class="brand" href="{home}#inicio"><img src="{r}assets/solg-mark.png" alt="" width="36" height="23"><span>DJ SolG</span></a>
    <nav aria-label="{'Principal' if lang == 'pt' else 'Main'}">{links}<a class="lang" href="{other_href}" hreflang="{o['lang']}" lang="{o['lang']}" aria-label="{t['other_name']}">{t['other_label']}</a></nav>
  </div>
</header>
"""


def footer(lang, r, home):
    t = T[lang]
    return f"""<footer class="foot">
  <div class="wrap foot__in">
    <p>© <span id="ano">2026</span> DJ SolG · João Pedro Solagna</p>
    <p><a href="{home}epk.html">{t['press']}</a></p>
  </div>
</footer>
<script src="{r}assets/site.js?v={VER}"></script>
</body>
</html>
"""


def yt(vid, title):
    return (f'<iframe src="https://www.youtube-nocookie.com/embed/{vid}" title="{esc(title)}" loading="lazy" '
            'allow="accelerometer; autoplay; clipboard-write; encrypted-media; gyroscope; picture-in-picture; web-share" '
            'referrerpolicy="strict-origin-when-cross-origin" allowfullscreen></iframe>')


def date_of(pe, lang):
    return pe["show"] if lang == "pt" else pe["show_en"]


def photo_alt(ev, idx, lang):
    if ev is None:
        return idx[lang]
    return PAST_EVENTS[ev]["photos"][idx][1][lang]


# ---------------------------------------------------------------- página inicial
def page_index(lang):
    t = T[lang]
    r = rel(0 if lang == "pt" else 1)
    other = "en/" if lang == "pt" else "../"
    out = [head(lang, t["title"], t["desc"], r), header(lang, r, "", other)]

    upcoming = "".join(f"""
      <li class="row" data-date="{e['date']}"><span class="row__date">{e['show'] if lang == 'pt' else e['show'][3:] + '/' + e['show'][:2]}</span><span class="row__name">{esc(e['name'])}</span><span class="row__place">{esc(e['place'])}</span><span class="row__tag row__tag--next">{'Próxima' if lang == 'pt' else 'Next'}</span></li>""" for e in EVENTS)
    past = list(PAST_EVENTS)
    past_rows = "".join(f"""
      <li class="row row--past"><span class="row__date">{date_of(pe, lang)}</span><span class="row__name">{esc(pe['name'][lang])}</span><span class="row__place">{esc(pe['place'])}</span><span class="row__tag">{t['ended']}</span></li>""" for pe in past)
    s0 = SETS[0]
    past_rows += f"""
      <li class="row row--past"><span class="row__date">{'06/09' if lang == 'pt' else 'Sep 6'}</span><span class="row__name">{esc(s0['title'][lang])}</span><span class="row__place">Monumento Sino da Paz · Frei Rogério, SC</span><span class="row__tag">{t['ended']}</span></li>"""
    no_dates = f'<p class="note" data-no-dates{"" if not EVENTS else " hidden"}>{t["no_dates"]}</p>'

    sets = "".join(f"""
      <article class="set">
        <div class="set__video">{yt(s['video'], 'DJ SolG, ' + s['title'][lang])}</div>
        <h3>{esc(s['title'][lang])}</h3>
        <p class="muted">{esc(s['meta'][lang])}</p>
        <a class="link" href="sets/{s['slug']}.html">{t['tracklist']}</a>
      </article>""" for s in SETS)

    gal = "".join(f"""
        <figure class="ph"><img src="{r}{src}" alt="{esc(photo_alt(ev, idx, lang))}" loading="lazy"></figure>""" for src, ev, idx in GALLERY)
    reels = "".join(f"""
        <figure class="reel"><video class="autoloop" src="{r}{v}.mp4" poster="{r}{v}.jpg" muted loop playsinline preload="none" aria-label="{esc(cap[lang])}"></video><button type="button" class="reel__sound" aria-pressed="false" data-on="{t['sound_on']}" data-off="{t['sound_off']}">{t['sound_on']}</button></figure>""" for v, cap in PAST_EVENTS[0]["reels"])

    order = [pid for _, _, ids in PL_GROUPS for pid in ids]
    pls = "".join(f"""
        <li><a href="https://tidal.com/playlist/{pid}" target="_blank" rel="noopener"><img src="{r}assets/playlists/{PLAYLISTS[pid][2]}.jpg" alt="" loading="lazy" width="200" height="200"><span>{esc(PLAYLISTS[pid][0])}</span><small>{PLAYLISTS[pid][1]} {t['tracks']}</small></a></li>""" for pid in order)

    out.append(f"""
<main>
<section class="hero" id="inicio">
  <div class="wrap hero__in">
    <div class="hero__text">
      <p class="kicker">{t['region']}</p>
      <h1><img src="{r}assets/solg-logo-full.png" alt="DJ SolG" width="948" height="728"></h1>
      <p class="lead">{t['hero']}</p>
      <div class="actions">
        <a class="btn" href="{wa(lang)}" target="_blank" rel="noopener">{t['hire']}</a>
        <a class="link" href="#sets">{t['see_sets']}</a>
      </div>
    </div>
    <div class="hero__media">
      <video class="autoloop" src="{r}assets/eventos/sesteo-tocando-dia.mp4" poster="{r}assets/eventos/sesteo-tocando-dia.jpg" autoplay muted loop playsinline preload="auto" aria-label="{'DJ SolG tocando no Sesteo' if lang == 'pt' else 'DJ SolG playing at Sesteo'}"></video>
    </div>
  </div>
</section>

<section class="sec" id="agenda">
  <div class="wrap">
    <h2>{t['agenda']}</h2>
    {no_dates}
    <ul class="rows">{upcoming}{past_rows}
    </ul>
    <p class="muted small">{t['also']}</p>
  </div>
</section>

<section class="sec" id="sets">
  <div class="wrap">
    <div class="sec__head"><h2>{t['sets']}</h2><a class="link" href="{YOUTUBE}" target="_blank" rel="noopener">{t['channel']}</a></div>
    <div class="sets">{sets}
    </div>
  </div>
</section>

<section class="sec" id="fotos">
  <div class="wrap">
    <h2>{t['photos']}</h2>
    <div class="photos">{gal}
    </div>
    <div class="reels">{reels}
    </div>
  </div>
</section>

<section class="sec" id="playlists">
  <div class="wrap">
    <h2>{t['playlists']}</h2>
    <ul class="pls">{pls}
    </ul>
  </div>
</section>

<section class="sec" id="sobre">
  <div class="wrap about">
    <h2>{t['about']}</h2>
    <p class="lead">{t['bio']}</p>
  </div>
</section>

<section class="sec sec--contact" id="contato">
  <div class="wrap contact">
    <div>
      <h2>{t['contact']}</h2>
      <p class="lead">{t['contact_lead']}</p>
      <div class="actions">
        <a class="btn" href="{wa(lang)}" target="_blank" rel="noopener">{t['hire']}</a>
      </div>
      <p class="muted small">{t['gear_line']}</p>
    </div>
    <dl class="contact__list">
      <dt>WhatsApp</dt><dd><a href="{wa(lang)}" target="_blank" rel="noopener">{WHATS_SHOW}</a></dd>
      <dt>E-mail</dt><dd><a href="mailto:{EMAIL}">{EMAIL}</a></dd>
      <dt>Instagram</dt><dd><a href="{INSTAGRAM}" target="_blank" rel="noopener">@joaosolagna</a></dd>
      <dt>YouTube</dt><dd><a href="{YOUTUBE}" target="_blank" rel="noopener">@DJjSolG</a></dd>
      <dt>{t['press']}</dt><dd><a href="epk.html">{'Abrir' if lang == 'pt' else 'Open'}</a></dd>
    </dl>
  </div>
</section>
</main>
""")
    out.append(footer(lang, r, ""))
    return "".join(out)


# ---------------------------------------------------------------- página de set
def page_set(lang, s):
    t = T[lang]
    r = rel(1 if lang == "pt" else 2)
    other = ("../en/sets/" if lang == "pt" else "../../sets/") + s["slug"] + ".html"
    out = [head(lang, f"{s['title'][lang]} · DJ SolG", s["about"][lang], r), header(lang, r, "../", other)]
    blocks = []
    n = 0
    for ph in s.get("tracklist", []):
        items = []
        for tr in ph["tracks"]:
            n += 1
            items.append(f"<li><span>{n:02d}</span>{tr}</li>")
        rng = ph["range"][lang] if isinstance(ph["range"], dict) else ph["range"]
        if lang == "en":
            rng = rng.replace(" a ", " to ")
        name = ph["name"][lang].replace(" · ", ": ")
        if ph["start"] is None:
            label = f'<span class="tl__time">{rng}</span>'
        else:
            label = f'<button type="button" class="tl__time tl__jump" data-start="{ph["start"]}" aria-label="{t["play_from"]} {rng.split(" ")[0]}">{rng}</button>'
        blocks.append(f"""
      <div class="tl__block">
        <div class="tl__head"><h3>{name}</h3>{label}</div>
        <ol>{''.join(items)}</ol>
      </div>""")
    has_jump = any(ph["start"] is not None for ph in s.get("tracklist", []))
    others = "".join(f'<li><a class="link" href="{o["slug"]}.html">{esc(o["title"][lang])}</a></li>' for o in SETS if o is not s)
    event_link = (f'<a class="link" href="{s["event_url"]}" target="_blank" rel="noopener">{"Página do evento" if lang == "pt" else "Event page"}</a>'
                  if s.get("event_url") else "")
    out.append(f"""
<main>
<section class="sec sec--first">
  <div class="wrap narrow">
    <a class="link back" href="../#sets">{t['back']}</a>
    <h1 class="page-title">{esc(s['title'][lang])}</h1>
    <p class="muted">{esc(s['meta'][lang])}</p>
    <p class="lead">{esc(s['about'][lang])}</p>
    <div class="set__video set__video--big" data-video="{s['video']}">{yt(s['video'], 'DJ SolG, ' + s['title'][lang])}</div>
    <p class="actions"><a class="link" href="https://youtu.be/{s['video']}" target="_blank" rel="noopener">YouTube</a>{event_link}</p>
  </div>
</section>
<section class="sec">
  <div class="wrap narrow">
    <h2>{t['tracklist']}</h2>
    {'<p class="muted">' + t['set_tl_lead'] + '</p>' if has_jump else ''}
    <div class="tl">{''.join(blocks)}
    </div>
  </div>
</section>
<section class="sec">
  <div class="wrap narrow">
    <h2>{t['other_sets']}</h2>
    <ul class="plain">{others}</ul>
    <div class="actions"><a class="btn" href="{wa(lang)}" target="_blank" rel="noopener">{t['hire']}</a></div>
  </div>
</section>
</main>
""")
    out.append(footer(lang, r, "../"))
    return "".join(out)


# ---------------------------------------------------------------- press kit
def page_epk(lang):
    t = T[lang]
    r = rel(0 if lang == "pt" else 1)
    other = "en/epk.html" if lang == "pt" else "../epk.html"
    out = [head(lang, t["epk_title"], t["desc"], r), header(lang, r, "./", other)]
    sets = "".join(f'<li>{esc(s["title"][lang])}, {esc(s["meta"][lang])}. <a href="https://youtu.be/{s["video"]}">youtu.be/{s["video"]}</a></li>' for s in SETS)
    played = "".join(f"<li>{esc(p)}</li>" for p in PLAYED[lang])
    gear = "".join(f"<li>{esc(g)}</li>" for g in GEAR[lang])
    rider = "".join(f"<li>{esc(g)}</li>" for g in RIDER[lang])
    out.append(f"""
<main class="wrap narrow epk">
  <div class="epk__top">
    <img class="epk__logo" src="{r}assets/solg-logo-full.png" alt="DJ SolG" width="948" height="728">
    <div>
      <h1 class="page-title">DJ SolG</h1>
      <p class="muted">João Pedro Solagna</p>
      <p class="no-print actions"><button type="button" class="btn" data-print>{t['epk_save']}</button></p>
    </div>
  </div>
  <div class="epk__photos">
    <img src="{r}assets/eventos/sesteo-por-do-sol.jpg" alt="{esc(PAST_EVENTS[0]['photos'][0][1][lang])}">
    <img src="{r}assets/eventos/sesteo-cabine.jpg" alt="{esc(PAST_EVENTS[0]['photos'][3][1][lang])}">
    <img src="{r}assets/eventos/yuji-lago.jpg" alt="{esc(PAST_EVENTS[1]['photos'][0][1][lang])}">
  </div>
  <dl class="facts">
    <dt>{t['epk_styles']}</dt><dd>{t['epk_styles_v']}</dd>
    <dt>{t['epk_format']}</dt><dd>{t['epk_format_v']}</dd>
    <dt>{t['epk_region']}</dt><dd>{t['region']}</dd>
    <dt>WhatsApp</dt><dd>{WHATS_SHOW}</dd>
    <dt>E-mail</dt><dd>{EMAIL}</dd>
  </dl>
  <section class="epk__sec"><h2>{t['about']}</h2><p>{t['bio']}</p></section>
  <section class="epk__sec"><h2>{t['epk_played']}</h2><ul>{played}</ul></section>
  <section class="epk__sec"><h2>{t['epk_videos']}</h2><ul>{sets}</ul></section>
  <section class="epk__sec"><h2>{t['epk_gear']}</h2><ul>{gear}</ul><p class="muted">{t['epk_nosound']}</p></section>
  <section class="epk__sec"><h2>{t['epk_rider']}</h2><ul>{rider}</ul></section>
  <section class="epk__sec"><h2>{t['contact']}</h2><ul>
    <li>WhatsApp: <a href="{WHATS_LINK}">{WHATS_SHOW}</a></li>
    <li>E-mail: <a href="mailto:{EMAIL}">{EMAIL}</a></li>
    <li>Instagram: <a href="{INSTAGRAM}">@joaosolagna</a></li>
    <li>Site: <a href="https://jaozao1337.github.io/djsolg/">jaozao1337.github.io/djsolg</a></li>
  </ul></section>
</main>
""")
    out.append(footer(lang, r, "./"))
    return "".join(out)


def write(path, content):
    full = os.path.join(ROOT, path)
    os.makedirs(os.path.dirname(full), exist_ok=True)
    with open(full, "w", encoding="utf-8") as fh:
        fh.write(content)
    print("ok", path)


if __name__ == "__main__":
    for lang in ("pt", "en"):
        d = "" if lang == "pt" else "en/"
        write(d + "index.html", page_index(lang))
        write(d + "epk.html", page_epk(lang))
        for s in SETS:
            write(d + "sets/" + s["slug"] + ".html", page_set(lang, s))
