"""Roteiro de cada Reel.

cenas: (clipe, início no bruto em s, duração no bruto em s, velocidade). Velocidade 0.6 = câmera lenta.
textos: de/até em segundos do vídeo final; pos = 'alto', 'baixo' ou 'centro'.
Cada cena começa 0,4 s antes do fim da anterior (transição suave).
"""

KIDS_COR = 'eq=gamma=1.22:contrast=1.05:saturation=1.12:brightness=0.02,unsharp=5:5:0.3'
FIM_KIDS = {'kids': True, 'titulo': 'Kit de Arte<br>Kids', 'texto': '3 aulas em vídeo + todo o material incluso',
                'chips': ['Miçangas', 'Ritmos em papel', 'Bordado'],
                'datas': 'Para crianças de 7 a 12 anos<br>Encomendas até 15/12 · Entrega até 22/12',
                'zap': 'WhatsApp (21) 96884-3029', 'dur': 4.5}

REELS = {
    'shabat': {
        'arquivo': '01-shabat-shalom',
        'cenas': [
            ('L461', 3.4, 3.3, 0.6),   # acende a vela no castiçal dourado
            ('L462', 0.4, 2.0, 0.7),   # as duas velas acesas
            ('L467', 1.2, 3.0, 0.75),  # castiçal na mão
            ('L473', 0.1, 2.4, 0.8),   # castiçal turquesa, de baixo para cima
            ('L482', 1.8, 3.0, 0.7),   # acende a vela no castiçal turquesa
            ('L438', 1.0, 3.5, 0.8),   # detalhe da travessa de chalá
            ('L450', 0.3, 2.4, 0.8),   # detalhe do cálice
            ('L445', 0.5, 2.4, 0.8),   # cálice inteiro
        ],
        'textos': [
            {'de': 0.2, 'ate': 4.9, 'pos': 'alto', 'eyebrow': 'Judaica pintada à mão', 'titulo': 'Shabat <em>Shalom</em>'},
            {'de': 7.8, 'ate': 11.3, 'pos': 'baixo', 'tam': 'm', 'titulo': 'Cada letra, cada flor,<br><em>pintada à mão.</em>'},
            {'de': 17.9, 'ate': 21.8, 'pos': 'alto', 'tam': 'm', 'titulo': 'Para a mesa do Shabat:<br><em>travessa, cálice e castiçais.</em>'},
        ],
        'fim': {'titulo': 'Peças que atravessam<br><em>gerações.</em>', 'texto': 'Judaica pintada à mão, sob encomenda.',
                'chamada': 'Encomende pelo link na bio'},
        'capa': 1.6,
    },
    'detalhes': {
        'arquivo': '02-detalhes-que-so-a-mao-faz',
        'xf': 0.25,
        'cenas': [
            ('L486', 1.0, 1.5, 0.75),  # manta do Elefante Real
            ('L501', 0.2, 1.4, 0.7),   # Relógio Imari
            ('L547', 0.6, 1.6, 0.8),   # araras da jardineira
            ('L567', 0.1, 1.6, 0.8),   # garça da placa
            ('L438', 1.5, 1.6, 0.8),   # prato de Shabat
            ('L533', 0.3, 1.6, 0.8),   # tampa vista de cima
            ('L581', 1.0, 1.6, 0.8),   # aparelho Horta
            ('L473', 0.4, 1.6, 0.8),   # castiçal turquesa
        ],
        'textos': [
            {'cena': 0, 'mais': 0.1, 'dur': 3.3, 'pos': 'centro', 'titulo': 'Detalhes que só<br><em>a mão</em> faz.'},
        ],
        'fim': {'titulo': 'Cada peça,<br><em>uma obra única.</em>', 'texto': 'Porcelana pintada à mão, sob encomenda.',
                'chamada': 'Encomende pelo link na bio', 'dur': 3.0},
        'capa': 1.0,
    },
    'elefante': {
        'arquivo': '03-elefante-real',
        'cenas': [
            ('L484', 0.3, 3.8, 0.75),  # de lado, passeando pela peça
            ('L486', 0.2, 3.3, 0.7),   # a manta de perto
            ('L485', 0.2, 2.6, 0.75),  # tromba e presas
            ('L483', 0.2, 3.1, 0.8),   # três quartos
        ],
        'textos': [
            {'cena': 0, 'mais': 0.2, 'dur': 4.0, 'pos': 'alto', 'eyebrow': 'Acervo Pituá', 'titulo': 'Elefante <em>Real</em>'},
            {'cena': 1, 'mais': 0.4, 'dur': 3.6, 'pos': 'baixo', 'tam': 'm', 'titulo': 'Relevo, dourado<br>e mandalas,<br><em>pintados à mão.</em>'},
        ],
        'fim': {'titulo': 'Uma peça única.<br><em>A sua também pode ser.</em>', 'texto': 'Arte sob encomenda.',
                'chamada': 'Encomende pelo link na bio'},
        'capa': 1.6,
    },
    'relogio': {
        'arquivo': '04-relogio-imari',
        'cenas': [
            # L490P e L492P: os mesmos clipes com os ponteiros acrescentados (reels/ponteiros.py)
            ('L490P', 0.2, 3.5, 0.7),  # do detalhe para a peça inteira
            ('L500', 0.2, 3.6, 0.8),   # a paisagem da base
            ('L501', 0.1, 1.7, 0.6),   # detalhe da lateral
            ('L492P', 0.2, 3.2, 0.8),  # de frente
        ],
        'textos': [
            {'cena': 0, 'mais': 0.2, 'dur': 4.2, 'pos': 'alto', 'eyebrow': 'Acervo Pituá', 'titulo': 'Relógio <em>Imari</em>'},
            {'cena': 1, 'mais': 0.4, 'dur': 3.6, 'pos': 'baixo', 'tam': 'm', 'titulo': 'Inspirado na<br>porcelana japonesa,<br><em>pintado traço a traço.</em>'},
        ],
        'fim': {'titulo': 'Uma peça única.<br><em>A sua também pode ser.</em>', 'texto': 'Arte sob encomenda.',
                'chamada': 'Encomende pelo link na bio'},
        'capa': 2.0,
    },
    'mesa': {
        'arquivo': '05-arte-tambem-vai-a-mesa',
        'cenas': [
            ('L506', 1.0, 2.6, 0.7),   # Queijeira Hibisco: abre a tampa
            ('L511', 3.0, 4.0, 0.8),   # a tampa na mão
            ('L512', 0.6, 2.0, 0.8),   # Manteigueira Borboletas chegando à mesa
            ('L519', 6.5, 3.6, 0.8),   # passando manteiga no pão
            ('L523', 19.5, 4.0, 0.8),  # Latinhas Sardinha & Atum
            ('L529', 0.3, 3.0, 0.7),   # pote com tampa: abre e aparece o homus
            ('L541', 8.0, 4.0, 1.0),   # petisqueira com queijo e uvas
        ],
        'textos': [
            {'cena': 0, 'mais': 0.1, 'dur': 3.6, 'pos': 'alto', 'eyebrow': 'Feitas para usar', 'titulo': 'Arte também<br>vai <em>à mesa.</em>'},
            {'cena': 3, 'mais': 0.3, 'dur': 3.6, 'pos': 'alto', 'tam': 'm', 'titulo': 'Manteigueira,<br>queijeira,<br><em>petisqueira…</em>'},
            {'cena': 5, 'mais': 0.3, 'dur': 3.6, 'pos': 'baixo', 'tam': 'm', 'titulo': 'Peças únicas para os<br><em>momentos de todo dia.</em>'},
        ],
        'fim': {'titulo': 'Sua mesa,<br><em>do seu jeito.</em>', 'texto': 'Peças pintadas à mão, sob encomenda.',
                'chamada': 'Encomende pelo link na bio'},
        'capa': 1.2,
    },
    'jardineira': {
        'arquivo': '06-jardineira-mata-atlantica',
        'cenas': [
            ('L544', 0.1, 1.5, 0.6),   # a jardineira inteira
            ('L546', 0.2, 3.3, 0.8),   # tucano
            ('L547', 0.2, 2.4, 0.7),   # araras
            ('L548', 0.2, 2.9, 0.8),   # papagaio
            ('L551', 0.2, 3.4, 0.8),   # tucano de bico colorido
        ],
        'textos': [
            {'cena': 0, 'mais': 0.2, 'dur': 4.8, 'pos': 'alto', 'eyebrow': 'Acervo Pituá', 'titulo': 'Jardineira<br><em>Mata Atlântica</em>'},
            {'cena': 3, 'mais': 0.3, 'dur': 3.2, 'pos': 'baixo', 'tam': 'm', 'titulo': 'Tucanos, araras<br>e papagaios,<br><em>pintados à mão.</em>'},
        ],
        'fim': {'titulo': 'A natureza brasileira<br><em>em porcelana.</em>', 'texto': 'Arte sob encomenda.',
                'chamada': 'Encomende pelo link na bio'},
        'capa': 3.5,
    },
    'mezuza': {
        'arquivo': '07-mezuza',
        'cenas': [
            ('L555', 0.0, 2.4, 0.6),   # a mão toca a mezuzá
            ('L558', 0.2, 1.8, 0.6),   # na porta de casa
            ('L563', 0.4, 2.2, 0.7),   # outra mezuzá
            ('L562', 0.3, 1.6, 0.7),   # a porta aberta
        ],
        'textos': [
            {'cena': 0, 'mais': 0.2, 'dur': 3.6, 'pos': 'baixo', 'eyebrow': 'Mezuzá pintada à mão', 'tam': 'm', 'titulo': 'A bênção<br><em>na porta de casa.</em>'},
        ],
        'fim': {'titulo': 'Para proteger<br>e <em>receber bem.</em>', 'texto': 'Mezuzás pintadas à mão, sob encomenda.',
                'chamada': 'Encomende pelo link na bio'},
        'capa': 3.2,
    },
    'jantar': {
        'arquivo': '08-mesa-posta',
        'cenas': [
            ('L576', 0.5, 3.0, 0.75),  # pratos chegando à mesa
            ('L577', 0.2, 2.5, 0.75),  # detalhe dos tomates e cogumelos
            ('L581', 0.3, 3.6, 0.8),   # Aparelho para Risoto Horta
            ('L583', 0.3, 3.6, 0.8),   # a mesa posta
            ('L586', 2.6, 2.0, 0.75),  # servindo na travessa
        ],
        'textos': [
            {'cena': 0, 'mais': 0.2, 'dur': 3.4, 'pos': 'alto', 'eyebrow': 'Mesa posta', 'titulo': 'Para receber<br><em>com arte.</em>'},
            {'cena': 2, 'mais': 0.3, 'dur': 3.8, 'pos': 'alto', 'tam': 'm', 'eyebrow': 'Aparelho para Risoto', 'titulo': 'Uma horta inteira,<br><em>pintada à mão.</em>'},
        ],
        'fim': {'titulo': 'Uma mesa que<br><em>ninguém esquece.</em>', 'texto': 'Aparelhos e travessas pintados à mão, sob encomenda.',
                'chamada': 'Encomende pelo link na bio'},
        'capa': 1.6,
    },
    # ——— Kit de Arte Pituá Kids (clipes da pasta Kids: BRUTOS=.../kids) ———
    # clipes gerados: arteN (fotos com zoom lento), ritmos (reels/ritmos.py) e kitcaixa (foto do kit sobre a mesa)
    'kids-bordado': {
        'arquivo': 'kids-02-bordado',
        'xf': 0.3,
        'cor': KIDS_COR,
        'cenas': [
            ('8016', 0.5, 3.0, 1.0),    # o barco bordado, pronto (gancho)
            ('0976', 119.5, 3.0, 1.0),  # os 3 cartões para escolher
            ('0976', 13.0, 6.0, 2.0),   # começando: agulha e linha
            ('8014', 25.0, 335.0, 40.0),  # a criança bordando as velas (acelerado)
            ('8014', 540.0, 205.0, 40.0), # o sol e as ondas (acelerado)
            ('0976', 139.0, 8.0, 2.0),  # as ondas prontas
            ('8016', 1.0, 5.0, 1.0),    # resultado final
        ],
        'textos': [
            {'cena': 0, 'mais': 0.1, 'dur': 2.7, 'kids': True, 'pos': 'alto', 'titulo': 'Bordado para<br>crianças? Sim!'},
            {'cena': 1, 'mais': 0.3, 'dur': 2.5, 'kids': True, 'pos': 'baixo', 'cor': 1, 'titulo': '3 desenhos<br>para escolher'},
            {'cena': 2, 'mais': 0.3, 'dur': 2.5, 'kids': True, 'pos': 'baixo', 'cor': 2, 'titulo': 'Os furinhos<br>já vêm prontos'},
            {'cena': 3, 'mais': 0.5, 'dur': 4.5, 'kids': True, 'pos': 'baixo', 'cor': 3, 'titulo': 'É só passar a linha,<br>ponto por ponto'},
            {'cena': 6, 'mais': 0.3, 'dur': 4.0, 'kids': True, 'pos': 'alto', 'cor': 0, 'titulo': 'E no final<br>fica assim!'},
        ],
        'fim': FIM_KIDS,
        'capa': 1.0,
    },
    'kids-ferias': {
        'arquivo': 'kids-01-ferias-chegando',
        'xf': 0.25,
        'cor': KIDS_COR,
        'cenas': [
            ('0981', 60.0, 300.0, 100.0),  # miçangas indo para os fios (bem acelerado)
            ('8003', 0.5, 2.5, 1.0),       # 1. quadro de miçangas pronto
            ('ritmos', 0.0, 3.8, 1.0),     # 2. ritmos em papel: os quadros chegando na mesa
            ('8014', 200.0, 240.0, 80.0),  # 3. a criança bordando
            ('8016', 1.0, 2.0, 1.0),       #    o barco pronto
            ('kitcaixa', 0.2, 3.5, 1.0),   # a caixa com todo o material
        ],
        'textos': [
            {'cena': 0, 'mais': 0.1, 'dur': 2.8, 'kids': True, 'pos': 'alto', 'titulo': 'Férias chegando…<br>e agora?'},
            {'cena': 1, 'mais': 0.2, 'dur': 2.1, 'kids': True, 'pos': 'baixo', 'cor': 0, 'titulo': '1. Quadro de miçangas'},
            {'cena': 2, 'mais': 0.2, 'dur': 3.3, 'kids': True, 'pos': 'alto', 'cor': 1, 'titulo': '2. Ritmos em papel'},
            {'cena': 3, 'mais': 0.2, 'dur': 4.3, 'kids': True, 'pos': 'baixo', 'cor': 2, 'titulo': '3. Bordado'},
            {'cena': 5, 'mais': 0.2, 'dur': 3.1, 'kids': True, 'pos': 'alto', 'cor': 1, 'titulo': 'Todo o material incluso<br>+ aulas em vídeo'},
        ],
        'fim': FIM_KIDS,
        'capa': 1.2,
    },
    'kids-micangas': {
        'arquivo': 'kids-03-micangas',
        'xf': 0.3,
        'cor': KIDS_COR,
        'cenas': [
            ('8003', 0.3, 3.0, 1.0),        # o quadro pronto (gancho)
            ('0981', 10.0, 3.0, 1.0),       # o molde da borboleta e os fios no palito
            ('0981', 30.0, 420.0, 60.0),    # fileira por fileira (acelerado)
            ('0981', 490.0, 560.0, 60.0),   # cor por cor (acelerado)
            ('0981', 1062.0, 30.0, 6.0),    # terminando
            ('8004', 1.0, 4.0, 1.0),        # pronto, pendurado
            ('8005', 1.0, 3.0, 1.0),
        ],
        'textos': [
            {'cena': 0, 'mais': 0.1, 'dur': 2.7, 'kids': True, 'pos': 'baixo', 'titulo': 'Olha o que dá pra<br>fazer com miçangas!'},
            {'cena': 1, 'mais': 0.2, 'dur': 2.6, 'kids': True, 'pos': 'alto', 'cor': 1, 'titulo': 'Escolha o tema:<br>coração, borboleta<br>ou foguete'},
            {'cena': 2, 'mais': 0.4, 'dur': 4.5, 'kids': True, 'pos': 'alto', 'cor': 2, 'titulo': 'Siga o desenho,<br>fileira por fileira'},
            {'cena': 3, 'mais': 0.4, 'dur': 4.0, 'kids': True, 'pos': 'alto', 'cor': 3, 'titulo': 'cor por cor…'},
            {'cena': 5, 'mais': 0.3, 'dur': 3.5, 'kids': True, 'pos': 'baixo', 'cor': 0, 'titulo': 'E no final<br>fica assim!'},
        ],
        'fim': FIM_KIDS,
        'capa': 1.0,
    },
    'kids-tres-artes': {
        'arquivo': 'kids-04-tres-artes',
        'xf': 0.25,
        'cor': KIDS_COR,
        'cenas': [
            ('kitcaixa', 0.2, 2.6, 1.0),   # o kit com todo o material
            ('8004', 2.0, 2.4, 1.0),       # 1. miçangas
            ('ritmos', 0.0, 3.8, 1.0),     # 2. ritmos em papel: os quadros chegando na mesa
            ('8016', 0.5, 2.4, 1.0),       # 3. bordado
            ('arte4', 0.2, 3.2, 1.0),      # a pergunta
        ],
        'textos': [
            {'cena': 0, 'mais': 0.1, 'dur': 2.3, 'kids': True, 'pos': 'alto', 'titulo': '3 artes<br>em 1 kit!'},
            {'cena': 1, 'mais': 0.15, 'dur': 2.1, 'kids': True, 'pos': 'baixo', 'cor': 0, 'titulo': '1. Miçangas'},
            {'cena': 2, 'mais': 0.15, 'dur': 3.4, 'kids': True, 'pos': 'alto', 'cor': 1, 'titulo': '2. Ritmos em papel'},
            {'cena': 3, 'mais': 0.15, 'dur': 2.1, 'kids': True, 'pos': 'baixo', 'cor': 2, 'titulo': '3. Bordado'},
            {'cena': 4, 'mais': 0.15, 'dur': 2.9, 'kids': True, 'pos': 'centro', 'cor': 3, 'titulo': 'Qual você faria<br>primeiro?<br>1, 2 ou 3?'},
        ],
        'fim': FIM_KIDS,
        'capa': 1.0,
    },
    'porcelana-ceramica': {
        # Vídeos da pasta Produção/porcelana x ceramica e fotos do acervo. Feito para a Nathaly narrar por cima.
        'arquivo': '20-porcelana-ou-ceramica',
        'cor': 'eq=contrast=1.06:saturation=1.08:brightness=0.01',
        'xf': 0.35,
        'cenas': [
            ('P8036', 0.1, 3.8, 1.0),    # 0 prateleira de cerâmica esmaltada
            ('P8038', 0.2, 4.6, 1.0),    # 1 prateleira de cerâmica
            ('P8040', 0.3, 3.6, 1.0),    # 2 xícara de cerâmica na mão
            ('P8035', 0.0, 4.2, 1.0),    # 3 boleiras de cerâmica esmaltada
            ('P8037', 0.2, 3.8, 1.0),    # 4 tigela esmaltada na mão
            ('A-cachepos-magnolia', 0, 2.7, 1.0),          # 5
            ('A-banquetas-jardim-oriental', 0, 2.7, 1.0),  # 6
            ('A-jardineira-mata-atlantica', 0, 2.7, 1.0),  # 7
            ('P8033', 0.3, 4.6, 1.0),    # 8 prateleira de porcelana
            ('P8034', 1.0, 5.2, 1.0),    # 9 xícara de porcelana na mão
            ('P8046', 0.5, 5.8, 1.0),    # 10 tintas em pó
            ('A-relogio-imari', 0, 2.2, 1.0),    # 11
            ('A-jarra-gladiolos', 0, 2.2, 1.0),  # 12
            ('A-vaso-rouen', 0, 2.2, 1.0),       # 13
            ('A-elefante-real', 0, 2.2, 1.0),    # 14
        ],
        'textos': [
            {'cena': 0, 'mais': 0.1, 'dur': 3.4, 'pos': 'centro', 'titulo': 'Porcelana<br>ou <em>cerâmica?</em>'},
            {'cena': 1, 'dur': 7.4, 'pos': 'alto', 'tam': 'm', 'eyebrow': 'Cerâmica', 'titulo': 'Argila comum,<br><em>porosa.</em>'},
            {'cena': 3, 'dur': 7.2, 'pos': 'alto', 'tam': 'm', 'eyebrow': 'Cerâmica esmaltada', 'titulo': 'Cerâmica com uma<br><em>camada de vidro.</em>'},
            {'cena': 5, 'dur': 6.9, 'pos': 'baixo', 'tam': 'm', 'eyebrow': 'Na Pituá', 'titulo': 'Pintada com<br><em>tinta de porcelana.</em>'},
            {'cena': 8, 'dur': 8.9, 'pos': 'alto', 'tam': 'm', 'eyebrow': 'Porcelana', 'titulo': 'Caulim queimado a<br><em>mais de 1.200 °C.</em>'},
            {'cena': 10, 'dur': 5.1, 'pos': 'alto', 'tam': 'm', 'eyebrow': 'Na Pituá', 'titulo': 'Pigmentos que<br><em>voltam ao forno.</em>'},
            {'cena': 11, 'dur': 6.9, 'pos': 'baixo', 'tam': 'm', 'titulo': 'Pintadas à mão,<br><em>nenhuma igual a outra.</em>'},
        ],
        'fim': {'titulo': 'Arte<br><em>sob encomenda.</em>', 'texto': 'Porcelana e cerâmica pintadas à mão.',
                'chamada': 'Encomende pelo link na bio', 'dur': 3.5},
        'capa': 1.2,
    },
    'tacas-iniciais': {
        # Encomenda: taças com iniciais de florzinhas (pasta Produção/taça letras).
        'arquivo': '21-tacas-com-iniciais',
        'cor': 'eq=contrast=1.06:saturation=1.1:brightness=0.01',
        'xf': 0.35,
        'cenas': [
            ('P8267', 0.1, 4.6, 1.0),   # as taças na mesa (corta antes do pote amarelo)
            ('P8268', 3.0, 5.2, 1.0),   # taça B na mão
            ('P8269', 0.2, 3.2, 1.0),   # taça R
            ('P8270', 0.3, 4.2, 1.0),   # taça M
        ],
        'textos': [
            {'cena': 0, 'mais': 0.2, 'dur': 3.9, 'pos': 'alto', 'tam': 'm', 'eyebrow': 'Feito sob encomenda',
             'titulo': 'Uma taça para<br><em>cada inicial.</em>'},
            {'cena': 1, 'mais': 0.6, 'dur': 4.4, 'pos': 'baixo', 'tam': 'm',
             'titulo': 'Letras de florzinhas,<br><em>pintadas à mão.</em>'},
        ],
        'fim': {'titulo': 'Sua ideia,<br><em>pintada à mão.</em>', 'texto': 'Peças personalizadas sob encomenda.',
                'chamada': 'Encomende pelo link na bio', 'dur': 3.4},
        'capa': 1.5,
    },
    'lata-sardinha': {
        # Encomenda: lata de sardinha de porcelana (pasta Produção/lata sardinha).
        'arquivo': '22-lata-de-sardinha',
        'cor': 'eq=contrast=1.06:saturation=1.1:brightness=0.01',
        'xf': 0.35,
        'cenas': [
            ('P8263', 2.0, 3.0, 1.0),   # a lata pronta, de perto: o gancho
            ('LW1', 12.0, 3.9, 1.5),    # listras azuis na lateral
            ('LW3', 2.0, 4.5, 1.5),     # as letras SARDINES
            ('LW3', 51.0, 3.6, 1.5),    # a borda com bolinhas
            ('LW2', 15.0, 4.2, 1.5),    # o peixinho no centro
            ('LW2', 55.5, 3.0, 1.0),    # encaixando a tampa
            ('P8050', 0.2, 2.6, 0.8),   # a tampa na bancada, entre os pincéis
            ('P8263', 0.0, 3.4, 1.0),   # a lata pronta, a câmera se aproxima
        ],
        'textos': [
            {'cena': 0, 'mais': 0.2, 'dur': 3.0, 'pos': 'alto', 'tam': 'm', 'eyebrow': 'Feito sob encomenda',
             'titulo': 'Parece uma<br><em>lata de sardinha…</em>'},
            {'cena': 1, 'mais': 0.2, 'dur': 2.3, 'pos': 'alto', 'tam': 'm',
             'titulo': '…mas é porcelana<br><em>pintada à mão.</em>'},
            {'cena': 2, 'mais': 0.3, 'dur': 4.6, 'pos': 'alto', 'tam': 'm',
             'titulo': 'Letra por letra,<br><em>pincelada por pincelada.</em>'},
        ],
        'fim': {'titulo': 'Do jeitinho<br><em>que você imaginou.</em>', 'texto': 'Peças personalizadas sob encomenda.',
                'chamada': 'Encomende pelo link na bio', 'dur': 3.4},
        'capa': 1.0,
    },
    'oficina-aniversario': {
        'arquivo': '23-oficina-criativa-aniversario',
        'cor': 'eq=contrast=1.05:saturation=1.08:brightness=0.01', 'xf': 0.3,
        'cenas': [
            ('OWAr', 4.0, 3.0, 1.0),   # a mesa cheia, todo mundo trabalhando
            ('OWAf', 0.8, 2.6, 1.0),   # pincel nas flores
            ('OWAb', 4.5, 2.4, 1.0),   # aplicando os corações
            ('O8439', 1.0, 2.4, 1.0),  # limões
            ('OWAr', 10.5, 3.0, 1.0),  # a artista ajudando as convidadas
            ('OWA1', 7.5, 2.6, 1.0),   # convidada concentrada
            ('O8442', 1.5, 2.4, 1.0),  # amores-perfeitos
            ('OWAb', 12.6, 2.6, 1.0),  # peixinhos
            ('OWAr', 30.5, 3.0, 1.0),  # a mesa vista de cima a baixo
            ('O4327', 0.5, 1.3, 1.0),  # taça V
            ('O4333', 0.8, 1.4, 1.0),  # taça M
            ('O4331', 0.3, 6.0, 1.0),  # os jogos americanos prontos, um a um
            ('OWAr', 52.0, 3.0, 1.0),  # a mesa comprida, no fim da oficina
            ('F36', 0.0, 3.0, 1.0),    # a foto do grupo
        ],
        'textos': [
            {'cena': 0, 'mais': 0.2, 'dur': 4.2, 'pos': 'alto', 'tam': 'm', 'eyebrow': 'Oficina criativa',
             'titulo': 'Um aniversário<br><em>com as mãos na arte.</em>'},
            {'cena': 1, 'mais': 2.1, 'dur': 3.9, 'pos': 'alto', 'tam': 'm',
             'titulo': 'Guardanapo, cola<br><em>e 4 jogos americanos lisos.</em>'},
            {'cena': 5, 'mais': 0.3, 'dur': 4.6, 'pos': 'alto', 'tam': 'm',
             'titulo': 'Cada uma cria<br><em>o seu, do seu jeito.</em>'},
            {'cena': 9, 'mais': 0.1, 'dur': 2.4, 'pos': 'baixo', 'tam': 'm',
             'titulo': 'Uma taça com inicial<br><em>para cada convidada.</em>'},
            {'cena': 11, 'mais': 0.5, 'dur': 5.0, 'pos': 'alto', 'tam': 'm',
             'titulo': 'Peças únicas,<br><em>feitas por elas.</em>'},
            {'cena': 13, 'mais': 0.2, 'dur': 2.7, 'pos': 'alto', 'tam': 'm',
             'titulo': 'Memórias<br><em>que ficam.</em>'},
        ],
        'fim': {'titulo': 'Leve a oficina<br><em>para a sua festa.</em>',
                'texto': 'Oficinas temáticas para aniversários, encontros entre amigas e empresas.',
                'chamada': 'Agende pelo link na bio', 'dur': 3.6},
        'capa': 1.0,
    },

    'dica-guardanapo': {
        # Dica de decoupage: soltar as camadas do guardanapo com fita adesiva.
        'arquivo': '24-dica-camadas-do-guardanapo',
        'cor': 'eq=contrast=1.05:saturation=1.08:brightness=0.01', 'xf': 0.3,
        'cenas': [
            ('DV1', 0.2, 4.0, 1.4),    # tentando soltar com os dedos
            ('DV2', 0.3, 3.2, 1.2),    # a fita adesiva na pontinha
            ('DV2', 3.6, 2.6, 1.0),    # puxa: a camada branca solta
            ('DV2', 11.4, 5.6, 1.3),   # a camada da frente fica inteira
        ],
        'textos': [
            {'cena': 0, 'mais': 0.1, 'dur': 2.7, 'pos': 'alto', 'tam': 'm', 'eyebrow': 'Dica de decoupage',
             'titulo': 'As camadas do guardanapo<br><em>não querem soltar?</em>'},
            {'cena': 1, 'mais': 0.2, 'dur': 2.5, 'pos': 'alto', 'tam': 'm',
             'titulo': 'Cole um pedacinho<br><em>de fita adesiva na ponta…</em>'},
            {'cena': 2, 'mais': 0.1, 'dur': 2.2, 'pos': 'alto', 'tam': 'm',
             'titulo': '…e puxe!'},
            {'cena': 3, 'mais': 0.3, 'dur': 3.6, 'pos': 'alto', 'tam': 'm',
             'titulo': 'A camada da frente<br><em>sai inteirinha.</em>'},
        ],
        'fim': {'titulo': 'Salve para<br><em>a sua próxima peça.</em>', 'texto': 'Mais dicas e oficinas de decoupage na Pituá.',
                'chamada': 'Siga @pituaartes', 'dur': 3.0},
        'capa': 1.0,
    },

    'castical-shabat': {
        # Encomenda: par de castiçais de Shabat com folhas azuis e letras em ouro.
        'arquivo': '25-castical-de-shabat',
        'cor': 'eq=contrast=1.05:saturation=1.08:brightness=0.01', 'xf': 0.3,
        'cenas': [
            ('C8272', 0.5, 3.2, 1.0),   # os castiçais prontos: o gancho
            ('C8070', 0.3, 2.6, 1.0),   # a porcelana ainda branca
            ('C8072', 3.5, 6.0, 2.0),   # misturando os tons de azul
            ('C8074z', 5.0, 5.4, 1.8),   # pintando as folhas
            ('C8074z', 16.0, 4.5, 1.8),  # mais folhas, de perto
            ('C8272', 13.5, 6.0, 1.3),  # na mão, girando
            ('CFOTO', 0.0, 3.4, 1.0),   # o par pronto
        ],
        'textos': [
            {'cena': 0, 'mais': 0.2, 'dur': 2.9, 'pos': 'alto', 'tam': 'm', 'eyebrow': 'Feito sob encomenda',
             'titulo': 'Castiçais<br><em>de Shabat.</em>'},
            {'cena': 1, 'mais': 0.2, 'dur': 2.3, 'pos': 'alto', 'tam': 'm',
             'titulo': 'Começa na<br><em>porcelana branca.</em>'},
            {'cena': 2, 'mais': 0.2, 'dur': 2.7, 'pos': 'alto', 'tam': 'm',
             'titulo': 'Os tons de azul<br><em>misturados à mão.</em>'},
            {'cena': 3, 'mais': 0.3, 'dur': 4.8, 'pos': 'baixo', 'tam': 'm',
             'titulo': 'Folha por folha,<br><em>no pincel.</em>'},
            {'cena': 5, 'mais': 0.3, 'dur': 3.9, 'pos': 'alto', 'tam': 'm',
             'titulo': 'Shabat e Shalom<br><em>escritos em ouro.</em>'},
        ],
        'fim': {'titulo': 'Do jeitinho<br><em>que você imaginou.</em>', 'texto': 'Peças personalizadas sob encomenda.',
                'chamada': 'Encomende pelo link na bio', 'dur': 3.4},
        'capa': 1.0,
    },

    'tinta-porcelana': {
        # Como se faz a tinta de porcelana: pigmento em pó + óleo de copaíba, e o forno fixa.
        'arquivo': '26-como-se-faz-a-tinta',
        'cor': 'eq=contrast=1.05:saturation=1.08:brightness=0.01', 'xf': 0.3,
        'cenas': [
            ('C8072z', 0.3, 3.2, 1.2),   # o pigmento em pó vai para o azulejo
            ('C8072z', 3.6, 2.4, 1.0),   # a gota de óleo de copaíba
            ('C8072z', 5.0, 6.0, 1.8),   # misturando com a espátula
            ('C8074z', 5.0, 5.4, 1.8),   # pintando o castiçal
            ('C8272', 13.5, 6.0, 1.2),   # a peça pronta, depois do forno
        ],
        'textos': [
            {'cena': 0, 'mais': 0.1, 'dur': 2.7, 'pos': 'alto', 'tam': 'm', 'eyebrow': 'Pintura em porcelana',
             'titulo': 'A tinta começa assim:<br><em>pigmento em pó.</em>'},
            {'cena': 1, 'mais': 0.1, 'dur': 2.1, 'pos': 'alto', 'tam': 'm',
             'titulo': 'Para virar tinta,<br><em>um óleo especial.</em>'},
            {'cena': 2, 'mais': 0.1, 'dur': 3.1, 'pos': 'alto', 'tam': 'm',
             'titulo': 'Eu uso<br><em>óleo de copaíba.</em>'},
            {'cena': 3, 'mais': 0.2, 'dur': 2.6, 'pos': 'baixo', 'tam': 'm',
             'titulo': 'Depois da pintura…'},
            {'cena': 4, 'mais': 0.2, 'dur': 4.5, 'pos': 'alto', 'tam': 'm',
             'titulo': '…vai ao forno a 800 °C<br><em>e a tinta se fixa.</em>'},
        ],
        'fim': {'titulo': 'Arte feita<br><em>para durar.</em>', 'texto': 'Peças de porcelana pintadas à mão, sob encomenda.',
                'chamada': 'Siga @pituaartes', 'dur': 3.0},
        'capa': 1.0,
    },

    'vela-tie-dye': {
        # Velas tie-dye: um texto só do começo ao fim e o passo a passo na legenda do post.
        'arquivo': '29-vela-tie-dye',
        'xf': 0.3,
        'cenas': [
            ('VL1', 0.0, 7.4, 1.0),   # as velas coloridas sobre a toalha xadrez
            ('VL2', 0.0, 5.0, 0.9),   # embaladas, prontas para presentear
        ],
        'textos': [
            {'de': 0.2, 'ate': 12.4, 'pos': 'alto', 'eyebrow': 'Passo a passo',
             'titulo': 'Como fazer<br><em>vela tie-dye</em>'},
            {'de': 2.8, 'ate': 12.4, 'pos': 'alto', 'eyebrow': 'Passo a passo', 'so_leia': True,
             'titulo': 'Como fazer<br><em>vela tie-dye</em>', 'leia': 'Leia a legenda ↓'},
        ],
        'fim': {'titulo': '', 'dur': 3.0},
        'capa': 1.0,
    },

    'mural-orquideas': {
        # Mural da casa da Nathaly: parede sem graça + 4 azulejos que sobraram de uma obra.
        # Ordem da pintura: primeiro as orquídeas, depois a borda. Versão longa, com mais pintura e montagem.
        'arquivo': '30-mural-de-orquideas',
        'cor': 'eq=contrast=1.06:saturation=1.12:brightness=0.01', 'xf': 0.25,
        'cenas': [
            ('M09', 0.3, 7.5, 2.6),     # gancho: a câmera chega no mural pronto
            ('M01', 0.2, 3.8, 1.2),     # as tintas e os pincéis
            ('M21', 0.0, 12.0, 2.2),    # o painel começando: as primeiras flores
            ('M18', 1.5, 8.5, 1.6),     # pintando a orquídea
            ('M19', 3.0, 11.0, 2.4),    # o pincel de perto
            ('M20', 5.0, 17.0, 3.2),    # os pontinhos nas pétalas
            ('M19', 31.0, 7.0, 1.8),    # mais uma pétala
            ('M02', 0.2, 5.8, 1.6),     # as orquídeas prontas no azulejo
            ('M04', 0.3, 10.0, 2.4),    # de perto
            ('M05', 0.0, 6.4, 1.3),     # pintando a borda, à mão
            ('M06', 0.0, 6.3, 1.4),     # montando o painel na mesa
            ('M16T', 0.0, 2.6, 1.0),    # obra: começa a argamassa
            ('M16T', 2.7, 4.3, 1.6),    # a argamassa na parede
            ('M16T', 10.8, 4.7, 1.5),   # os azulejos sobem
            ('M16T', 15.5, 4.8, 1.7),   # a borda vai entrando
            ('M16T', 20.3, 6.3, 1.7),   # o mural se completa
            ('M10', 22.0, 12.0, 2.6),   # detalhes de perto
            ('M14', 17.0, 10.0, 2.8),   # mais detalhes
            ('M13', 0.5, 5.5, 1.6),     # pronto, entre as plantas
            ('M15', 0.5, 7.5, 2.2),     # o mural na parede, de longe
        ],
        'textos': [
            {'cena': 0, 'mais': 0.1, 'dur': 2.6, 'pos': 'alto', 'tam': 'm', 'eyebrow': 'Arte na parede',
             'titulo': 'Uma parede sem graça<br><em>virou isso.</em>'},
            {'cena': 1, 'mais': 0.1, 'dur': 2.8, 'pos': 'alto', 'tam': 'm',
             'titulo': '4 azulejos que sobraram de uma obra,<br><em>tintas e pincel.</em>'},
            {'cena': 2, 'mais': 0.1, 'dur': 5.0, 'pos': 'alto', 'tam': 'm',
             'titulo': 'Primeiro,<br><em>as orquídeas…</em>'},
            {'cena': 4, 'mais': 0.1, 'dur': 4.2, 'pos': 'alto', 'tam': 'm',
             'titulo': '…pétala<br><em>por pétala.</em>'},
            {'cena': 7, 'mais': 0.1, 'dur': 3.2, 'pos': 'alto', 'tam': 'm',
             'titulo': 'Flor<br><em>por flor.</em>'},
            {'cena': 9, 'mais': 0.2, 'dur': 4.4, 'pos': 'alto', 'tam': 'm',
             'titulo': 'Depois, a borda,<br><em>folha por folha.</em>'},
            {'cena': 10, 'mais': 0.2, 'dur': 4.0, 'pos': 'alto', 'tam': 'm',
             'titulo': 'Montando<br><em>o painel.</em>'},
            {'cena': 11, 'mais': 0.1, 'dur': 4.6, 'pos': 'alto', 'tam': 'm',
             'titulo': 'Então, a obra:<br><em>a argamassa na parede…</em>'},
            {'cena': 13, 'mais': 0.2, 'dur': 7.8, 'pos': 'alto', 'tam': 'm',
             'titulo': '…e azulejo<br><em>por azulejo.</em>'},
            {'cena': 16, 'mais': 0.2, 'dur': 7.6, 'pos': 'alto', 'tam': 'm',
             'titulo': 'Cada detalhe<br><em>pintado à mão.</em>'},
            {'cena': 18, 'mais': 0.2, 'dur': 6.0, 'pos': 'alto', 'tam': 'm',
             'titulo': 'Pronto: a parede<br><em>ganhou vida.</em>'},
        ],
        'fim': {'titulo': '', 'dur': 3.0},  # o vídeo do logo entra sozinho
        'capa': 1.0,
    },

    'vira-ouro': {
        # Trend do áudio "no que que eu sou ruim? tudo que eu me proponho a fazer vira ouro".
        # O vídeo sai sem som: o áudio entra no Instagram com "Usar áudio". Cortes rápidos (~1,3 s)
        # quase só cenas de pintura (sem decoupage), poucas peças prontas; o mural pronto entra no "olha a obra de arte".
        'arquivo': '32-vira-ouro',
        'cor': 'eq=contrast=1.06:saturation=1.12:brightness=0.01', 'xf': 0.12,
        'cenas': [
            ('LW1', 20.0, 3.0, 2.0),    # pintando a latinha de sardinha
            ('C8074', 5.0, 2.8, 2.0),   # pintando o castiçal
            ('M20', 30.0, 2.8, 2.0),    # pintando as flores do mural
            ('C8072', 3.0, 2.8, 2.0),   # a tinta no azulejo
            ('L490P', 0.4, 1.4, 1.0),   # relógio Imari, já com os ponteiros
            ('M05', 1.0, 2.8, 2.0),     # a borda do mural
            ('LW2', 30.0, 2.8, 2.0),    # mais latinha
            ('M19', 10.0, 2.8, 2.0),    # pintando as orquídeas
            ('M18', 2.0, 2.8, 2.0),     # o caule da orquídea
            ('M09', 0.3, 6.0, 2.6),     # "olha a obra de arte": o mural pronto
            ('M20', 80.0, 2.8, 2.0),    # o pincel na orquídea
            ('C8074', 12.0, 2.8, 2.0),  # mais castiçal
            ('P8268', 1.0, 1.4, 1.0),   # taça com inicial pronta
            ('M20', 60.0, 2.8, 2.0),    # mais flores
            ('LW1', 45.0, 2.8, 2.0),    # detalhe da latinha
            ('M19', 25.0, 2.8, 2.0),    # pétala por pétala
            ('M19', 33.0, 2.8, 2.0),    # mais orquídea
            ('M05', 4.0, 2.8, 2.0),     # folha por folha
            ('M18', 20.0, 2.8, 2.0),    # mais pintura
            ('M13', 0.0, 6.4, 1.6),     # final: o mural na parede
        ],
        'textos': [
            {'de': 0.15, 'ate': 25.4, 'pos': 'alto', 'tam': 'm',
             'titulo': 'Eu tentando descobrir<br><em>no que eu sou ruim</em>'},
            {'cena': 19, 'mais': 0.3, 'dur': 3.6, 'pos': 'alto', 'tam': 'm',
             'titulo': 'Spoiler:<br><em>ainda não descobri.</em>'},
        ],
        'fim': {'titulo': ''},
        'capa': 13.0,
    },
}
