# -*- coding: utf-8 -*-
"""Dados do site. Preencha CONFIG com os dados reais da Max Concretos e rode: python build.py"""

CONFIG = {
    "site_url": "",    # ex.: "https://www.maxconcretos.com.br"
    "whatsapp": "",    # só números com DDI e DDD, ex.: "5531999999999"
    "telefone": "",    # ex.: "(31) 3333-3333"
    "email": "",       # ex.: "orcamento@maxconcretos.com.br"
    "endereco": "",
    "horario": "",     # ex.: "Segunda a sexta, 7h às 17h"
    "regiao": "",      # ex.: "Belo Horizonte e região metropolitana"
    "cnpj": "",
}

# slug, família, nome, chamada, resistência, abatimento, usos, cuidados, texto
PRODUTOS = [
 ("convencional", "Concreto", "Concreto convencional", "A base de fundações, pilares, vigas e lajes.",
  "C20 a C40", "80 a 120 mm",
  ["Sapatas e blocos de fundação", "Pilares, vigas e lajes", "Pisos e calçadas", "Muros de arrimo"],
  ["Não acrescente água no canteiro: ela reduz a resistência", "Vibre em camadas, sem encostar o vibrador na armadura", "Inicie a cura assim que a superfície firmar"],
  ["É o concreto dosado em central para lançamento direto pela bica do caminhão, com carrinhos ou jericas. Atende a maior parte das estruturas de casas, sobrados e edifícios.",
   "Chegar pronto elimina a betoneira no canteiro, o estoque de areia e brita e a variação de traço entre uma massada e outra."]),
 ("bombeavel", "Concreto", "Concreto bombeável", "Para chegar onde o caminhão não chega.",
  "C20 a C40", "100 a 160 mm",
  ["Lajes em pavimentos elevados", "Terrenos com acesso difícil", "Grandes volumes com prazo curto", "Fundações afastadas da rua"],
  ["Informe altura, distância e obstáculos antes do pedido", "Reserve área nivelada para a bomba", "Verifique rede elétrica aérea sobre o ponto de montagem"],
  ["Tem dosagem e consistência ajustadas para passar pela tubulação sem separar os materiais. O lançamento é mais rápido e exige menos gente transportando concreto.",
   "O bombeamento é um serviço combinado com o fornecimento: o equipamento é escolhido conforme a altura, a distância e o volume da concretagem."]),
 ("alto-desempenho", "Concreto", "Alto desempenho", "Mais resistência e durabilidade em peças exigentes.",
  "C55 ou superior", "Conforme projeto",
  ["Pilares muito solicitados", "Ambientes agressivos", "Obras de arte especiais", "Desforma antecipada"],
  ["Exige especificação do projetista", "Faça concretagem de teste quando possível", "A cura úmida é ainda mais importante"],
  ["Usa adições e aditivos para reduzir a porosidade, o que aumenta a resistência e a vida útil da estrutura.",
   "Permite seções menores em pilares e melhor proteção da armadura em locais com umidade, sulfatos ou maresia."]),
 ("autoadensavel", "Concreto", "Autoadensável", "Preenche a fôrma sem vibração.",
  "C25 a C50", "Espalhamento 550 a 850 mm",
  ["Peças com muita armadura", "Paredes de concreto", "Fôrmas estreitas", "Superfícies aparentes"],
  ["Vede bem as fôrmas", "Dimensione o escoramento para maior pressão lateral", "Controle o lançamento para não formar juntas frias"],
  ["É muito fluido e coeso: escoa e se compacta pelo próprio peso, envolvendo a armadura sem vibrador.",
   "Reduz ruído, mão de obra e falhas de preenchimento, com acabamento mais uniforme."]),
 ("com-fibras", "Concreto", "Concreto com fibras", "Controle de fissuras em pisos e pavimentos.",
  "C25 a C40", "80 a 140 mm",
  ["Pisos industriais", "Pátios e estacionamentos", "Pré-moldados", "Concreto projetado"],
  ["O tipo e o teor de fibra vêm do projeto", "Planeje as juntas do piso", "Fibra não substitui armadura sem cálculo"],
  ["Fibras sintéticas ou metálicas distribuídas na massa ajudam a conter a fissuração e melhoram a resistência a impacto.",
   "Em alguns projetos a fibra reduz etapas de montagem de tela, o que agiliza a execução."]),
 ("leve", "Concreto", "Concreto leve", "Menos peso sobre a estrutura.",
  "Conforme densidade", "Conforme projeto",
  ["Enchimento de lajes rebaixadas", "Regularização de coberturas", "Elementos de vedação", "Reformas"],
  ["Defina se a função é estrutural ou de enchimento", "Proteja da perda rápida de água", "Confira a densidade especificada"],
  ["Substitui parte dos agregados por materiais leves ou incorpora ar, baixando a densidade.",
   "Alivia cargas em reformas e enchimentos e melhora o conforto térmico."]),
 ("permeavel", "Concreto", "Concreto permeável", "Deixa a água da chuva atravessar o piso.",
  "Baixa a média", "Consistência seca",
  ["Calçadas e passeios", "Estacionamentos leves", "Praças e ciclovias", "Áreas de infiltração"],
  ["Precisa de base drenante", "Não indicado para tráfego pesado", "Limpe periodicamente para não colmatar"],
  ["Tem vazios interligados que permitem a passagem da água, ajudando a drenagem e a recarga do solo.",
   "O desempenho depende do conjunto: revestimento, base e subleito."]),
 ("colorido", "Concreto", "Concreto colorido", "Cor na massa, sem pintura.",
  "C20 a C35", "80 a 120 mm",
  ["Fachadas aparentes", "Pisos decorativos", "Praças e áreas de lazer", "Sinalização de piso"],
  ["Aprove uma amostra antes", "Peça todo o volume de uma etapa de uma vez", "Proteja a superfície durante a obra"],
  ["O pigmento é misturado na central e a cor acompanha toda a espessura da peça.",
   "Pequenas variações de tom são naturais e dependem de cura, fôrma e clima."]),
 ("argamassa-estabilizada", "Argamassa", "Argamassa estabilizada", "Chega pronta e continua trabalhável por horas.",
  "Conforme uso", "Pronta para aplicar",
  ["Assentamento de blocos", "Revestimento de paredes", "Obras com várias frentes", "Canteiros sem espaço"],
  ["Guarde em caixas estanques", "Respeite o prazo de uso informado", "Cubra a superfície com película de água ao armazenar"],
  ["Recebe aditivo que controla a pega, permitindo o uso ao longo do expediente ou além, conforme a especificação.",
   "Dispensa mistura no canteiro e reduz sobra, poeira e desperdício."]),
 ("contrapiso", "Argamassa", "Argamassa para contrapiso", "Base plana para o revestimento.",
  "Conforme carga", "Semisseca ou fluida",
  ["Regularização de lajes", "Caimento em áreas molhadas", "Base para porcelanato", "Piso radiante"],
  ["Limpe e umedeça a base", "Marque níveis e mestras", "Respeite a cura antes de revestir"],
  ["Pode ser semisseca, sarrafeada da forma tradicional, ou autonivelante, aplicada por equipe especializada.",
   "A escolha depende da espessura, da área e do revestimento que virá por cima."]),
 ("reboco", "Argamassa", "Argamassa para reboco", "Parede regular com menos retrabalho.",
  "Conforme norma", "Pronta para aplicar",
  ["Paredes internas", "Fachadas", "Tetos", "Muros"],
  ["Faça chapisco antes", "Controle a espessura", "Evite sol direto e vento forte nas primeiras horas"],
  ["Traço dosado em central para boa aderência e acabamento, igual do primeiro ao último metro.",
   "Fachadas pedem argamassa própria para exposição ao tempo."]),
 ("assentamento", "Argamassa", "Argamassa de assentamento", "Juntas uniformes para alvenaria firme.",
  "Conforme bloco", "Pronta para aplicar",
  ["Alvenaria de vedação", "Alvenaria estrutural", "Blocos cerâmicos", "Blocos de concreto"],
  ["Compatibilize a resistência com o bloco", "Mantenha a espessura das juntas", "Não reaproveite argamassa endurecida"],
  ["Une os blocos e distribui os esforços da parede. Na alvenaria estrutural, segue o que o projeto determinar."]*1),
]

SERVICOS = [
 ("Bombeamento", "Bomba lança ou estacionária escolhida conforme altura, distância e volume da peça."),
 ("Programação de concretagem", "Intervalo entre caminhões combinado com o ritmo da sua equipe, para evitar junta fria."),
 ("Orientação no pedido", "Ajuda para informar resistência, consistência, brita e volume sem erro."),
]

ETAPAS = [
 ("Pedido", "Você informa obra, local, volume, resistência do projeto e data desejada."),
 ("Proposta", "Retornamos com especificação, condições e forma de lançamento."),
 ("Dosagem", "Os materiais são pesados na central conforme o traço definido."),
 ("Transporte", "O balão gira durante o trajeto para manter a mistura homogênea."),
 ("Recebimento", "Confira a nota, faça o ensaio de abatimento e molde os corpos de prova."),
 ("Cura", "Mantenha a peça úmida por pelo menos 7 dias. É aqui que a resistência se forma."),
]

FAQ = [
 ("Qual resistência de concreto eu devo pedir?", "A que está no projeto estrutural. Para concreto armado, a NBR 6118 parte de C20, e ambientes mais agressivos pedem classes maiores. Sem projeto, procure um engenheiro antes de concretar."),
 ("Como calculo o volume?", "Multiplique comprimento, largura e espessura, em metros. Some de 5% a 10% de folga para perdas e irregularidades. A calculadora desta página faz essa conta."),
 ("Com quanta antecedência devo pedir?", "Quanto antes, melhor, principalmente para grandes volumes ou quando houver bombeamento. A data é confirmada na proposta."),
 ("Posso colocar água no caminhão para facilitar?", "Não. Água a mais reduz a resistência e aumenta fissuras. Se precisar de concreto mais fluido, peça com essa consistência."),
 ("O que é o ensaio de abatimento (slump)?", "É o teste com o cone metálico feito na chegada do caminhão. Ele mostra se a consistência está dentro do pedido."),
 ("Para que servem os corpos de prova?", "São cilindros moldados com o concreto entregue e rompidos em laboratório, normalmente aos 28 dias, para confirmar a resistência."),
 ("Quanto tempo tenho para descarregar?", "O concreto começa a reagir assim que recebe água. Deixe fôrmas, equipe e acesso prontos antes da chegada. A NBR 7212 define os limites de tempo de transporte e descarga."),
 ("E se chover no dia?", "Avise a central. Chuva forte pode lavar a superfície e alterar a relação água/cimento. Tenha lona no canteiro e combine a reprogramação se necessário."),
]
