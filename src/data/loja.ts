/**
 * Loja: peças prontas para comprar. A venda é fechada pelo WhatsApp.
 * As fotos ficam em src/assets/loja/<slug>/01.jpg, 02.jpg…
 *
 * preco: valor em reais, só o número (ex.: 69.9). Vazio (0) = aparece "Consulte o valor".
 * vendido: true = a peça continua na página, marcada como vendida.
 */
export type Grupo = 'porcelana' | 'vidro' | 'decoupage';

export const grupos: Record<Grupo, { nome: string; texto: string }> = {
  porcelana: { nome: 'Porcelana pintada à mão', texto: 'Pintadas uma a uma, com tintas e ouro que vão ao forno.' },
  vidro: { nome: 'Vidro pintado à mão', texto: 'Cor e relevo sobre o vidro transparente.' },
  decoupage: { nome: 'Decoupage', texto: 'Estampas aplicadas à mão, em jogos para compor a mesa.' },
};

export interface Produto {
  slug: string;
  nome: string;
  grupo: Grupo;
  descricao: string;
  preco: number;
  /** Quantas peças vêm no jogo (aparece em letra menor abaixo do nome). */
  unidades?: number;
  vendido?: boolean;
}

const joia = (cor: string, nome: string, desc: string): Produto => ({
  slug: `joia-do-dia-${cor}`,
  nome: `Joia do Dia ${nome}`,
  grupo: 'porcelana',
  preco: 69.9,
  descricao: `Pratinho de porcelana pintado à mão, para guardar as joias do dia. ${desc}`,
});

export const produtos: Produto[] = [
  { slug: 'mezuza-hamsa-olho-grego', nome: 'Mezuzá Hamsá Olho Grego', grupo: 'porcelana', preco: 299.9,
    descricao: 'Mezuzá de porcelana pintada à mão, com hamsá de olhos gregos sobre fundo dourado.' },
  joia('listra-coral', 'Listra Coral', 'Pinceladas coral e filetes de ouro.'),
  joia('listra-turquesa', 'Listra Turquesa', 'Pinceladas turquesa e filetes de ouro.'),
  joia('listra-roxo', 'Listra Roxo', 'Pinceladas roxas e filetes de ouro.'),
  joia('listra-verde', 'Listra Verde', 'Pinceladas verdes e filetes de ouro.'),
  joia('limao-siciliano', 'Limão Siciliano', 'Dois limões-sicilianos com folhas e borda azul.'),
  joia('cereja', 'Cereja', 'Cerejas vermelhas e borda laranja com pontinhos de ouro.'),
  joia('flores-douradas', 'Flores Douradas', 'Flores em amarelo e ouro, com borda de pontinhos dourados.'),
  joia('folhagem', 'Folhagem', 'Dois ramos verdes, com pontos e filetes de ouro.'),
  joia('arabescos', 'Arabescos', 'Arabescos em relevo de ouro.'),
  joia('flor', 'Flor', 'Uma flor magenta no centro e borda de pétalas e traços dourados.'),

  { slug: 'prato-de-vidro-paisley-em-relevo', nome: 'Prato de Bolo de Vidro Paisley em Relevo', grupo: 'vidro', preco: 199.9,
    descricao: 'Prato de bolo de vidro transparente, pintado à mão, com paisleys coloridos e arabescos de ouro em relevo.' },

  { slug: 'prato-sobremesa-vidro-floral-turquesa', nome: 'Pratos de Sobremesa Floral Turquesa', grupo: 'decoupage', unidades: 4, preco: 129.9,
    descricao: 'Pratos de sobremesa de vidro em decoupage: hibiscos coloridos sobre fundo turquesa.' },
  { slug: 'prato-sobremesa-vidro-floral', nome: 'Pratos de Sobremesa Floral', grupo: 'decoupage', unidades: 4, preco: 129.9,
    descricao: 'Pratos de sobremesa de vidro em decoupage: flores coral com detalhes dourados.' },
  { slug: 'prato-sobremesa-vidro-arabescos', nome: 'Pratos de Sobremesa Arabescos', grupo: 'decoupage', unidades: 4, preco: 129.9,
    descricao: 'Pratos de sobremesa de vidro em decoupage: arabescos claros, dois em coral e dois em verde.' },
  { slug: 'jogo-americano-madeira-dupla-face', nome: 'Jogo Americano de Madeira Dupla Face', grupo: 'decoupage', unidades: 4, preco: 199.9,
    descricao: 'Jogo americano de madeira em decoupage, dupla face: azulejo azul de um lado e flores azuis sobre amarelo do outro.' },
  { slug: 'jogo-americano-flor-turquesa', nome: 'Jogo Americano Flor Turquesa', grupo: 'decoupage', unidades: 4, preco: 159.9,
    descricao: 'Jogo americano de fibra em decoupage, com hibiscos contornados de turquesa.' },
  { slug: 'jogo-americano-floral', nome: 'Jogo Americano Floral', grupo: 'decoupage', unidades: 4, preco: 159.9,
    descricao: 'Jogo americano de fibra em decoupage, com flores amarelas e vermelhas.' },
  { slug: 'jogo-americano-love', nome: 'Jogo Americano Love', grupo: 'decoupage', unidades: 4, preco: 159.9,
    descricao: 'Jogo americano de fibra em decoupage, com florzinhas e “love” em dourado.' },
];

export const unidadesTxt = (p: Produto) => (p.unidades ? `Jogo com ${p.unidades} unidades` : '');

export const precoTxt = (p: Produto) =>
  p.preco ? p.preco.toLocaleString('pt-BR', { style: 'currency', currency: 'BRL' }) : 'Consulte o valor';
