const CO=(()=>{
// Contornos vetorizados da arte oficial (assets/oficial/coisinho-perfil.png), em unidades de 1080 px.
// Não edite à mão: são o molde que garante a silhueta aprovada.
const CABECA = ' M121 779C128 777 147 769 160 763C168 759 204 742 208 740C209 739 212 737 215 736C232 728 238 725 240 724C241 723 249 719 254 717C262 714 279 716 286 720C288 721 291 722 292 723C294 724 302 729 309 732C329 743 363 755 388 760C398 762 404 764 407 764C409 764 411 765 413 765C415 765 418 766 420 766C421 766 425 767 427 767C449 770 473 772 508 772C537 772 556 770 571 768C573 768 576 767 578 767C579 767 583 766 584 766C586 766 589 765 591 765C593 765 596 764 598 764C600 764 603 763 605 763C607 762 611 761 614 761C618 760 623 759 626 758C629 757 635 756 638 755C642 755 646 753 649 752C662 748 666 747 675 747C687 747 698 743 730 727C773 705 823 664 847 629C855 617 857 615 859 610C861 608 863 605 864 603C865 601 868 595 871 589C888 554 895 532 898 504C898 502 899 497 899 494C900 486 900 463 898 455C898 454 898 452 897 450C894 427 890 410 883 392C867 353 847 324 816 298C805 288 805 288 803 279C799 260 788 233 779 217C777 215 775 211 773 209C764 193 745 175 728 163C710 151 693 144 669 137C658 135 657 135 640 133C632 132 596 132 589 133C586 133 581 134 578 134C571 135 564 136 556 137C554 138 551 138 549 138C544 139 514 147 507 149C504 150 495 153 487 156C473 160 466 163 445 171C439 173 426 179 416 183C413 184 409 187 406 188C400 190 378 202 371 205C368 207 364 209 362 210C354 215 351 217 345 220C342 222 336 226 333 228C327 231 312 241 305 246C303 248 299 250 296 253C280 264 246 291 240 298C239 298 237 301 234 303C224 312 213 324 201 338C186 354 168 382 159 400C133 454 127 499 142 542C150 564 162 587 175 602C183 611 184 613 184 624C184 634 183 636 179 642C175 648 166 662 162 668C160 672 157 676 156 678C152 684 138 707 135 712C134 714 132 718 131 720C125 731 113 754 111 760C104 777 107 783 121 779Z';
const RAIOS = ' M987 280C989 277 990 275 991 268C991 266 992 263 992 261C995 242 994 217 989 213C986 210 978 211 948 220C945 221 939 223 935 224C931 225 926 227 922 228C919 229 915 230 913 231C909 232 891 238 880 242C872 245 868 251 869 257C870 258 870 260 870 262C870 269 873 272 884 272C892 273 903 273 916 275C919 275 923 276 926 276C932 277 939 277 944 278C946 278 950 279 952 279C954 279 958 280 960 280C962 280 966 281 968 281C971 281 973 282 973 282C973 282 976 282 979 282L984 282 987 280Z  M850 216C852 215 854 214 863 208C868 206 878 199 882 197C888 193 891 192 897 188C900 186 904 183 906 183C907 182 910 180 912 179C914 178 918 176 921 174C924 172 928 170 930 169C936 166 942 162 949 159C952 157 957 154 959 153C961 152 965 150 967 148C983 140 983 134 967 112C950 86 939 75 931 79C929 79 902 106 895 114C893 117 890 119 889 120C882 127 853 162 846 173C844 175 841 179 839 182C828 197 827 198 836 209C842 217 845 218 850 216Z  M808 159C811 158 816 152 843 109C846 105 849 100 850 98C852 95 856 89 860 83C864 77 869 70 871 67C881 52 880 51 851 32C835 22 822 18 818 23C816 25 810 43 802 68C801 71 800 76 799 78C798 81 794 96 792 107C791 110 790 115 789 118C788 121 788 124 787 126C784 135 783 144 785 147C787 153 803 161 808 159Z';
const MANCHA = ' M253 908C258 908 259 907 259 902C259 900 260 896 260 893C264 847 298 796 339 775C347 771 347 771 336 767C315 760 295 751 275 739C267 734 269 734 255 741C249 744 239 749 233 752C221 758 222 757 213 772C196 798 182 824 179 840C178 842 178 846 177 848C174 861 177 878 183 886C193 899 208 906 227 908C230 908 233 909 233 909C233 909 247 909 253 908Z  M821 881C822 880 826 877 830 875C835 871 845 865 853 860C858 858 880 847 885 844C887 843 892 842 894 840C897 839 902 837 905 836C907 834 912 833 914 832C920 829 949 815 952 813C954 812 958 809 962 807C972 801 981 794 990 786C1009 770 1021 752 1022 738C1022 736 1023 733 1023 733C1023 732 1022 727 1020 723C1017 713 1000 707 983 710C981 711 978 711 976 712C959 714 918 729 902 739C901 739 896 742 891 744C886 747 881 749 879 750C877 751 875 753 873 754C871 755 866 758 862 760C846 769 847 767 874 734C879 727 886 718 889 715C891 711 895 707 897 705C899 702 904 696 909 690C914 684 923 673 929 666C961 629 972 612 984 589C992 572 998 554 1000 540C1001 538 1001 535 1002 533C1002 530 1002 515 1002 512C1001 510 1001 507 1000 504C996 481 978 458 958 450C957 449 955 448 953 448C946 444 931 440 922 439C918 438 918 439 918 443C921 463 921 492 919 511C919 513 918 517 918 519C917 524 915 537 913 543C913 545 911 550 911 552C902 585 882 623 860 650C836 680 791 718 766 731C765 732 763 733 762 734C760 735 757 736 755 738C752 739 748 741 746 743C733 750 726 753 708 761C699 764 699 764 709 770C734 782 764 809 788 841C794 849 809 871 811 877C815 883 816 884 821 881Z  M111 710C112 709 113 708 114 706C115 705 116 702 117 700C118 698 120 695 121 693C123 690 124 688 130 678C135 670 136 668 151 647C166 623 165 625 165 623C164 623 161 619 158 615C138 590 120 551 115 520C114 514 113 512 112 512C110 511 94 533 87 544C68 580 61 603 60 634C60 648 60 650 63 660C66 672 70 680 77 690C86 701 108 713 111 710Z';
// Coisinho articulado. Molde: arte oficial da COISMO. A cabeça é o contorno vetorizado do original;
// olhos, sobrancelhas, boca e membros são peças com parâmetros numéricos, então qualquer pose se mistura com outra.

const CORES = { tinta: '#141528', pele: '#feeccf', olho: '#fdeedd', sombra: '#d9bda4', azul: '#123de2', laranja: '#fd6b20', amarelo: '#fecd46' };
const CAIXA = { x: -50, y: 0, w: 1190, h: 1400 }, BUSTO = { x: 0, y: 0, w: 1080, h: 1080 };
const HX = 545, HY = 132, HG = -9, HS = .84; // posição do chapéu
const T = 22, rad = (g) => (g * Math.PI) / 180, mix = (a, b, k) => a + (b - a) * k;
const caminhos = {}, C = (k, d) => (caminhos[k] ??= new Path2D(d));

// ---------- molde neutro: exatamente a expressão da foto de perfil ----------
const OLHO = { alto: 0.21, ang: -11, baixo: 1, fechado: 0, px: 0.63, py: -0.08, pupila: 1 };
const NEUTRO = {
  cabeca: { giro: 0, x: 0, y: 0 }, corpo: { giro: 0, estica: 1, y: 0 },
  olhoE: { ...OLHO }, olhoD: { ...OLHO, alto: 0.38, ang: -14, px: 0.53, py: -0.17 },
  sobE: { p: [340, 381, 398, 366, 478, 383, 545, 373, 578, 318], w: [3, 11, 14, 27, 7] },
  sobD: { p: [612, 320, 636, 256, 690, 209, 726, 224, 745, 250], w: [10, 21, 26, 17, 5] },
  boca: { x: 579, y: 559, larg: 172, curva: 9, inclina: -1.5, abre: 97, bico: 0, dentes: 0, lingua: 1 },
  ruga: 1,
  maoE: { x: 205, y: 1010, giro: 100, dobra: -40, forma: 'solta', frente: 0 }, maoD: { x: 880, y: 1010, giro: 80, dobra: 40, forma: 'solta', frente: 0 },
  peE: { x: 440, y: 1335, giro: 0 }, peD: { x: 650, y: 1335, giro: 0 }, efeito: '', objeto: '',
};
const aberto = (o = {}) => ({ alto: 1.05, ang: 0, px: 0, py: 0, ...o });
const linha = (o) => ({ abre: 0, lingua: 0, ...o });
const E = (o) => fundir(NEUTRO, o);
function fundir(a, b) { const r = { ...a }; for (const k in b) r[k] = b[k] && typeof b[k] === 'object' && !Array.isArray(b[k]) ? fundir(a[k] || {}, b[k]) : b[k]; return r; }

const EXPRESSOES = {
  ironico: { nome: 'Irônico', quando: 'comentário ácido, duplo sentido', pose: E({ maoD: { x: 790, y: 1040, giro: 200, dobra: 130, forma: 'punho', frente: 1 } }) },
  pensativo: { nome: 'Pensativo', quando: 'levantar uma dúvida, ligar os pontos', pose: E({ olhoE: aberto({ alto: 0.62, ang: -4, px: 0.62, py: -0.5 }), olhoD: aberto({ px: 0.52, py: -0.58 }), sobE: { p: [300, 378, 370, 360, 460, 350, 545, 340, 560, 290], w: [4, 12, 17, 25, 6] }, sobD: { p: [612, 262, 640, 214, 690, 190, 730, 196, 768, 226] }, boca: linha({ x: 560, y: 610, larg: 120, curva: -16, inclina: -20 }), ruga: 0, maoD: { x: 610, y: 800, giro: 0, dobra: -170, forma: 'queixo', frente: 1 } }) },
  curioso: { nome: 'Curioso', quando: 'abrir um assunto, "sabia que..."', pose: E({ cabeca: { giro: 5 }, olhoE: aberto({ px: 0.35, py: -0.25, pupila: 1.15 }), olhoD: aberto({ px: 0.35, py: -0.25, pupila: 1.15 }), sobE: { p: [318, 300, 350, 268, 410, 250, 462, 258, 500, 286], w: [5, 15, 20, 15, 5] }, sobD: { p: [630, 262, 660, 218, 708, 200, 748, 212, 776, 240] }, boca: { abre: 58, larg: 130, curva: 12, y: 585, x: 590 }, ruga: 0, maoE: { x: 190, y: 880, giro: 215, forma: 'aberta', dobra: 50 }, efeito: 'raios' }) },
  desconfiado: { nome: 'Desconfiado', quando: 'algo não bate na história', pose: E({ olhoE: { alto: 0.05, ang: -6, px: 0.68, py: 0.12, baixo: 0.55 }, olhoD: { alto: 0.12, ang: 8, px: 0.66, py: 0.1, baixo: 0.6 }, sobE: { p: [300, 396, 370, 384, 460, 390, 540, 398, 578, 372], w: [4, 14, 20, 28, 10] }, sobD: { p: [600, 372, 650, 352, 710, 338, 768, 330, 806, 340], w: [10, 24, 22, 15, 4] }, boca: linha({ larg: 150, curva: -8, inclina: 10, y: 600 }), maoE: { x: 640, y: 940, giro: -12, dobra: 90, forma: 'punho', frente: 1 }, maoD: { x: 430, y: 985, giro: 188, dobra: -90, forma: 'punho', frente: 1 } }) },
  investigativo: { nome: 'Investigativo', quando: 'procurar pistas, analisar um detalhe', pose: E({ cabeca: { giro: -4 }, corpo: { giro: 3 }, olhoE: { alto: 0.02, ang: -9, px: 0.5, py: 0.2, baixo: 0.7 }, olhoD: aberto({ px: 0.2, py: 0.1, pupila: 1.25 }), sobE: { p: [300, 400, 370, 384, 460, 388, 540, 392, 578, 350], w: [4, 13, 19, 27, 9] }, sobD: { p: [612, 262, 640, 210, 695, 182, 742, 192, 778, 226] }, boca: linha({ x: 600, y: 612, larg: 105, curva: -12, inclina: -8 }), ruga: 0, maoD: { x: 865, y: 715, giro: -78, dobra: 110, forma: 'punho', frente: 1 }, objeto: 'lupa' }) },
  surpreso: { nome: 'Surpreso', quando: 'virada, número inesperado', pose: E({ cabeca: { giro: 3, y: -14 }, corpo: { estica: 1.05 }, olhoE: aberto({ alto: 1.1, pupila: 0.62 }), olhoD: aberto({ alto: 1.1, pupila: 0.62 }), sobE: { p: [310, 262, 348, 226, 410, 210, 466, 220, 505, 252], w: [5, 17, 22, 16, 5] }, sobD: { p: [622, 236, 652, 192, 704, 170, 750, 180, 782, 214] }, boca: { x: 580, y: 570, larg: 104, curva: -16, abre: 118, bico: 1, inclina: 0 }, ruga: 0, maoE: { x: 120, y: 800, giro: 240, forma: 'aberta', dobra: 60 }, maoD: { x: 960, y: 800, giro: -60, forma: 'aberta', dobra: -60 }, efeito: 'raios' }) },
  assustado: { nome: 'Assustado', quando: 'perigo, golpe, cena de medo', pose: E({ cabeca: { giro: -6, y: 8 }, corpo: { giro: -4, estica: 0.96 }, olhoE: aberto({ alto: 1.12, pupila: 0.42, px: 0.1 }), olhoD: aberto({ alto: 1.12, pupila: 0.42, px: 0.1 }), sobE: { p: [296, 318, 350, 282, 414, 248, 468, 226, 520, 222], w: [4, 14, 19, 18, 7] }, sobD: { p: [612, 214, 660, 206, 710, 220, 756, 246, 792, 284], w: [7, 18, 19, 14, 4] }, boca: { x: 580, y: 572, larg: 176, curva: 5, abre: 70, dentes: 1, lingua: 0, inclina: 0, triste: 1 }, ruga: 0, maoE: { x: 330, y: 800, giro: -70, dobra: 90, forma: 'aberta', frente: 1 }, maoD: { x: 800, y: 790, giro: 250, dobra: -90, forma: 'aberta', frente: 1 }, efeito: 'suor' }) },
  confuso: { nome: 'Confuso', quando: 'contradição, conta que não fecha', pose: E({ cabeca: { giro: 9 }, olhoE: aberto({ px: -0.35, py: -0.2, pupila: 0.85 }), olhoD: { alto: 0.35, ang: 9, px: 0.35, py: 0.1, pupila: 0.85 }, sobE: { p: [308, 286, 346, 248, 408, 230, 462, 242, 500, 278], w: [5, 16, 20, 15, 5] }, sobD: { p: [606, 318, 650, 300, 710, 298, 762, 308, 800, 330], w: [8, 20, 18, 14, 4] }, boca: linha({ x: 575, y: 602, larg: 140, curva: 0, inclina: -7, onda: 14 }), ruga: 0, maoE: { x: 170, y: 905, giro: 200, dobra: 45, forma: 'aberta' }, maoD: { x: 915, y: 905, giro: -20, dobra: -45, forma: 'aberta' }, efeito: 'pergunta' }) },
  revoltado: { nome: 'Revoltado', quando: 'injustiça, taxa escondida', pose: E({ cabeca: { giro: -3, y: 6 }, olhoE: { alto: 0.2, ang: 15, px: 0.35, py: 0.12, pupila: 0.8 }, olhoD: { alto: 0.22, ang: -17, px: -0.3, py: 0.12, pupila: 0.8 }, sobE: { p: [282, 338, 360, 356, 440, 386, 512, 412, 560, 424], w: [6, 20, 28, 30, 14] }, sobD: { p: [596, 412, 640, 388, 700, 352, 760, 320, 810, 308], w: [14, 30, 28, 20, 6] }, boca: { x: 582, y: 552, larg: 206, curva: 4, abre: 92, dentes: 1, lingua: 0, inclina: 0, triste: 1 }, maoE: { x: 210, y: 860, giro: 262, dobra: 70, forma: 'punho' }, maoD: { x: 880, y: 860, giro: -82, dobra: -70, forma: 'punho' }, efeito: 'raiva' }) },
  rindo: { nome: 'Rindo', quando: 'piada, final absurdo', pose: E({ cabeca: { giro: -5, y: -8 }, olhoE: { fechado: 1 }, olhoD: { fechado: 1 }, sobE: { p: [350, 276, 380, 248, 420, 238, 456, 246, 480, 270], w: [4, 13, 16, 13, 4] }, sobD: { p: [660, 236, 684, 210, 718, 200, 750, 210, 772, 236], w: [4, 13, 16, 13, 4] }, boca: { x: 585, y: 520, larg: 250, curva: 26, abre: 178, dentes: 0.7, lingua: 1, inclina: 2 }, ruga: 0, maoE: { x: 90, y: 790, giro: 205, dobra: 20, forma: 'aberta' }, maoD: { x: 975, y: 800, giro: -8, dobra: -14, forma: 'aberta' }, peE: { x: 370, y: 1322, giro: 10 }, efeito: 'raios' }) },
  narrando: { nome: 'Narrando', quando: 'explicação direta para quem assiste', pose: E({ olhoE: aberto({ alto: 0.72, ang: -4, px: 0.08, py: 0 }), olhoD: aberto({ alto: 0.8, ang: -4, px: -0.05, py: 0 }), sobE: { p: [312, 312, 352, 284, 414, 270, 470, 276, 512, 300], w: [5, 14, 19, 15, 5] }, sobD: { p: [622, 280, 654, 240, 704, 220, 748, 230, 780, 258] }, boca: { x: 580, y: 566, larg: 168, abre: 78, curva: 12 }, ruga: 0, maoE: { x: 170, y: 930, giro: 195, dobra: 60, forma: 'aberta' }, maoD: { x: 870, y: 1020, giro: 60, dobra: 40, forma: 'solta' } }) },
  apontando: { nome: 'Apontando', quando: 'mostrar algo na tela', pose: E({ cabeca: { giro: 4 }, corpo: { giro: 3 }, olhoE: { alto: 0.7, ang: -6, px: 0.6, py: 0 }, olhoD: aberto({ alto: 0.8, ang: -6, px: 0.5, py: 0 }), sobE: { p: [312, 322, 352, 296, 414, 284, 478, 290, 522, 308], w: [5, 14, 19, 15, 5] }, boca: { x: 590, y: 560, larg: 170, abre: 84 }, ruga: 0, maoD: { x: 935, y: 815, giro: -14, dobra: -20, forma: 'aponta' }, maoE: { x: 330, y: 1010, giro: -10, dobra: -120, forma: 'punho', frente: 1 } }) },
  correndo: { nome: 'Correndo', quando: 'pressa, fuga, transição', ciclo: true, pose: E({ cabeca: { giro: 6 }, corpo: { giro: 9 }, olhoE: aberto({ px: 0.55, pupila: 0.9 }), olhoD: aberto({ px: 0.5, pupila: 0.9 }), sobE: { p: [312, 300, 352, 272, 414, 256, 470, 260, 512, 280], w: [5, 14, 19, 15, 5] }, sobD: { p: [622, 262, 654, 218, 704, 198, 748, 208, 780, 236] }, boca: { x: 590, y: 560, larg: 180, abre: 92, dentes: 0.6 }, ruga: 0, maoE: { x: 250, y: 900, giro: -30, dobra: 80, forma: 'punho' }, maoD: { x: 830, y: 900, giro: 210, dobra: -80, forma: 'punho' }, efeito: 'velocidade' }) },
  reagindo: { nome: 'Reagindo', quando: 'resposta exagerada a um fato', pose: E({ cabeca: { giro: -9, x: -14 }, corpo: { giro: -7 }, olhoE: aberto({ alto: 1.1, px: 0.5, pupila: 0.75 }), olhoD: { alto: 0.3, ang: -16, px: 0.55, py: 0, pupila: 0.9 }, sobE: { p: [306, 258, 346, 220, 410, 204, 466, 216, 505, 250], w: [5, 17, 22, 16, 5] }, boca: { x: 575, y: 560, larg: 180, curva: -10, abre: 88, inclina: -8, dentes: 0.5 }, ruga: 1, maoE: { x: 95, y: 860, giro: 225, dobra: 60, forma: 'aberta' }, maoD: { x: 760, y: 865, giro: 190, dobra: 120, forma: 'aberta', frente: 1 }, efeito: 'raios' }) },
};

/** Mistura duas poses. Números interpolam; formas de mão e efeitos trocam no meio do caminho. */
function misturar(a, b, k) {
  if (k <= 0) return a; if (k >= 1) return b;
  if (typeof a === 'number' && typeof b === 'number') return mix(a, b, k);
  if (Array.isArray(a)) return a.map((v, i) => misturar(v, b[i], k));
  if (a && typeof a === 'object') { const r = {}; for (const c of new Set([...Object.keys(a), ...Object.keys(b)])) r[c] = a[c] === undefined ? b[c] : b[c] === undefined ? a[c] : misturar(a[c], b[c], k); return r; }
  return k < 0.5 ? a : b;
}
const poseDe = (id) => (EXPRESSOES[id] || EXPRESSOES.ironico).pose;

/** Vida: respiração, piscada, fala e passo. fala vai de 0 a 1 e vem do volume da narração. */
function animar(pose, { t = 0, fala = null, expressao = '', vida = 1, semente = 0 } = {}) {
  const p = structuredClone(pose), s = t + semente * 1.7;
  if (vida) { p.corpo.estica *= 1 + 0.008 * Math.sin(s * 2.1) * vida; p.cabeca.giro += 0.9 * Math.sin(s * 1.3) * vida; p.cabeca.y += 3 * Math.sin(s * 2.1 + 0.6) * vida; }
  if (fala !== null) { const v = Math.max(0, Math.min(1, fala)); p.boca = { ...p.boca, abre: v < 0.08 ? 0 : 22 + v * 112, larg: p.boca.larg * (0.86 + 0.18 * Math.sin(s * 9) * v), lingua: v > 0.3 ? 1 : 0.4 }; p.cabeca.y -= v * 7; p.cabeca.giro += v * 1.6 * Math.sin(s * 5); }
  const ciclo = 3.7, f = (((s + 1.3) % ciclo) + ciclo) % ciclo; if (vida && f < 0.16 && !p.olhoE.fechado) { const k = 1 - Math.abs(f - 0.08) / 0.08; for (const o of [p.olhoE, p.olhoD]) o.alto = mix(o.alto, -0.82, k); }
  if (EXPRESSOES[expressao]?.ciclo) {
    const w = s * 11, a = Math.sin(w), b = Math.cos(w);
    p.peE = { x: 500 + 190 * a, y: 1315 - 130 * Math.max(0, b), giro: 24 * -a }; p.peD = { x: 590 - 190 * a, y: 1315 - 130 * Math.max(0, -b), giro: 24 * a };
    p.maoE.x += 130 * -a; p.maoE.y -= 40 * Math.abs(a); p.maoD.x += 110 * a; p.maoD.y -= 40 * Math.abs(a); p.corpo.y -= 26 * Math.abs(b);
  }
  if (expressao === 'rindo' && vida) { p.cabeca.y -= 9 * Math.abs(Math.sin(s * 9)); p.corpo.estica *= 1 + 0.018 * Math.sin(s * 18); }
  if (expressao === 'assustado' && vida) { p.cabeca.x += 4 * Math.sin(s * 41); p.corpo.giro += 0.7 * Math.sin(s * 37); }
  return p;
}

// ---------- desenho ----------
function traco(c, p, w, cor = CORES.tinta) { // linha de pincel: engrossa e afina como no original
  const n = 28, pts = [], N = w.length, X = (i) => p[Math.max(0, Math.min(N - 1, i)) * 2], Y = (i) => p[Math.max(0, Math.min(N - 1, i)) * 2 + 1];
  const cr = (a, b, d, e, t) => 0.5 * (2 * b + (d - a) * t + (2 * a - 5 * b + 4 * d - e) * t * t + (3 * b - a - 3 * d + e) * t * t * t);
  for (let i = 0; i <= n; i++) { const u = (i / n) * (N - 1), k = Math.min(N - 2, Math.floor(u)), t = u - k; pts.push([cr(X(k - 1), X(k), X(k + 1), X(k + 2), t), cr(Y(k - 1), Y(k), Y(k + 1), Y(k + 2), t), Math.max(2.5, cr(w[Math.max(0, k - 1)], w[k], w[k + 1], w[Math.min(N - 1, k + 2)], t)) / 2]); }
  const L = [], R = []; pts.forEach(([x, y, r], i) => { const a = pts[Math.max(0, i - 1)], b = pts[Math.min(n, i + 1)], h = Math.hypot(b[0] - a[0], b[1] - a[1]) || 1, nx = -(b[1] - a[1]) / h, ny = (b[0] - a[0]) / h; L.push([x + nx * r, y + ny * r]); R.push([x - nx * r, y - ny * r]); });
  c.fillStyle = cor; c.beginPath(); [...L, ...R.reverse()].forEach(([x, y], i) => (i ? c.lineTo(x, y) : c.moveTo(x, y))); c.closePath(); c.fill();
  for (const [x, y, r] of [pts[0], pts[n]]) { c.beginPath(); c.arc(x, y, r, 0, 7); c.fill(); }
}

const POS = { E: { x: 419, y: 440, rx: 138, ry: 124, g: -7 }, D: { x: 705, y: 400, rx: 103, ry: 104, g: -4 } };
function olho(c, o, lado) {
  const P = POS[lado], pel = 17; c.save(); c.translate(P.x, P.y);
  if (o.fechado > 0.5) { const w = P.rx * 0.78; traco(c, [-w, 28, -w * 0.6, -24, 0, -46, w * 0.6, -24, w, 30], [8, 20, 24, 20, 8]); c.restore(); return; }
  // contorno = elipse cortada pela pálpebra; a pálpebra é uma reta inclinada, como no desenho aprovado
  const a = rad(o.ang), n = 60, alt = -o.alto * P.ry, base = o.baixo * P.ry, g = rad(P.g), pts = [];
  for (let i = 0; i < n; i++) { const u = (i / n) * Math.PI * 2, ex = Math.cos(u) * P.rx, ey = Math.sin(u) * P.ry; pts.push([ex * Math.cos(g) - ey * Math.sin(g), ex * Math.sin(g) + ey * Math.cos(g)]); }
  const corta = (l, f, inter) => { const s = []; l.forEach((p, i) => { const q = l[(i + 1) % l.length], d = f(p), e = f(q); if (d >= 0) s.push(p); if (d >= 0 !== e >= 0) { const k = d / (d - e), z = [mix(p[0], q[0], k), mix(p[1], q[1], k)]; s.push(z); inter.push(z); } }); return s; };
  const topo = [], fundo = []; let F = corta(pts, ([x, y]) => y - (alt + Math.tan(a) * x), topo); if (o.baixo < 1) F = corta(F, ([x, y]) => base - 0.12 * x - y, fundo);
  if (F.length > 2) {
    c.beginPath(); F.forEach(([x, y], i) => (i ? c.lineTo(x, y) : c.moveTo(x, y))); c.closePath(); c.fillStyle = CORES.olho; c.fill();
    c.save(); c.clip(); const r = lado === 'E' ? 48 : 43, X = o.px * P.rx, Y = o.py * P.ry; c.fillStyle = CORES.tinta; c.beginPath(); c.ellipse(X, Y, r * o.pupila, r * 1.14 * o.pupila, 0, 0, 7); c.fill();
    c.strokeStyle = CORES.olho; c.lineWidth = 5 * Math.min(1, o.pupila); c.lineCap = 'round'; c.beginPath(); c.ellipse(X, Y, r * o.pupila * 0.76, r * 0.88 * o.pupila, 0, -0.75, 0.1); c.stroke(); c.restore();
    c.strokeStyle = CORES.tinta; c.lineWidth = pel; c.lineJoin = 'round'; c.stroke(caminho(F));
  }
  if (topo.length === 2) { const [e, d] = topo.sort((x, y) => x[0] - y[0]), k = 22, dx = Math.cos(a), dy = Math.sin(a), m = lado === 'E' ? 1 : 0.7; traco(c, [e[0] - k * dx, e[1] - k * dy + 2, mix(e[0], d[0], 0.3), mix(e[1], d[1], 0.3), mix(e[0], d[0], 0.65), mix(e[1], d[1], 0.65), d[0] + 6 * dx, d[1] + 6 * dy], [6, 19 * m + 3, 22 * m + 3, 17]); }
  c.restore();
}
const caminho = (l) => { const p = new Path2D(); l.forEach(([x, y], i) => (i ? p.lineTo(x, y) : p.moveTo(x, y))); p.closePath(); return p; };

function boca(c, b) {
  c.save(); c.translate(b.x, b.y); c.rotate(rad(b.inclina)); const m = b.larg / 2; if (b.triste > 0.5 && b.abre >= 14) { c.translate(0, b.abre); c.scale(1, -1); }
  if (b.abre < 14) { const o = b.onda || 0; traco(c, [-m, -b.curva, -m * 0.5, b.curva * 0.4 - o, 0, b.curva * 0.6 + o * 0.6, m * 0.5, b.curva * 0.4 - o * 0.6, m, -b.curva + o * 0.5], [5, 13, 16, 14, 5]); c.restore(); return; }
  const d = b.abre, p = new Path2D(), k = b.bico;
  if (k > 0.5) p.ellipse(0, d * 0.42, m, d * 0.56, 0, 0, 7);
  else { p.moveTo(-m, 2); p.quadraticCurveTo(0, b.curva * 2, m, -2); p.bezierCurveTo(m * 0.97, d * 0.62, m * 0.5, d, -m * 0.02, d); p.bezierCurveTo(-m * 0.52, d, -m * 0.95, d * 0.55, -m, 2); }
  p.closePath(); c.lineJoin = 'round'; c.strokeStyle = c.fillStyle = CORES.tinta; c.lineWidth = 12; c.stroke(p); c.fill(p); c.save(); c.clip(p);
  if (b.lingua > 0.05) { c.fillStyle = CORES.laranja; c.beginPath(); c.ellipse(-m * 0.1, d * (1.16 - 0.24 * b.lingua), m * 0.68, d * 0.46 * b.lingua, 0.14, 0, 7); c.fill(); }
  if (b.dentes > 0.05) { c.fillStyle = CORES.olho; c.beginPath(); const h = Math.min(34, d * 0.34) * b.dentes; c.moveTo(-m, 0); c.quadraticCurveTo(0, b.curva * 2, m, -4); c.lineTo(m, h * 0.7); c.quadraticCurveTo(0, b.curva * 2 + h * 1.5, -m, h * 0.7); c.fill(); }
  c.restore(); c.lineWidth = 9; c.stroke(p); c.restore();
}

// Membros: todos os contornos primeiro, todos os preenchimentos depois. É isso que solda as peças em um corpo só.
const MAOS = {
  solta: { d: [[0, 0, 34, 0, 92], [30, 4, 62, 12, 60]], c: [[34, 2, 44]], r: [[56, 20, 40, 26]] },
  aberta: { d: [[58, -18, 128, -56, 40], [66, 0, 148, -4, 40], [58, 18, 124, 48, 40], [28, -26, 46, -98, 42]], c: [[40, 0, 50]], r: [[34, 6, 46, 14]] },
  aponta: { d: [[40, -20, 176, -30, 46], [26, -20, 66, -86, 42]], c: [[44, 6, 54]], r: [[64, 6, 92, 4], [62, 28, 86, 28]] },
  punho: { d: [[10, -30, 62, -38, 42]], c: [[42, 2, 58]], r: [[64, -10, 94, -14], [68, 10, 98, 10], [62, 30, 88, 34]] },
  queixo: { d: [[-30, -52, 118, -126, 70], [-48, -14, -100, -96, 62]], c: [[0, 0, 80], [62, -22, 46], [52, 34, 44]], r: [[22, -52, 72, -66], [58, 18, 82, 6]] },
};
function membro(ox, oy, m, esp) { const dx = m.x - ox, dy = m.y - oy, h = Math.hypot(dx, dy) || 1, p = new Path2D(); p.moveTo(ox, oy); p.quadraticCurveTo((ox + m.x) / 2 - (dy / h) * m.dobra, (oy + m.y) / 2 + (dx / h) * m.dobra, m.x, m.y); return { p, esp }; }
function mao(m, lado) { const f = MAOS[m.forma] || MAOS.solta, g = rad(m.giro), v = m.forma === 'queixo' ? 1 : lado, tr = (x, y) => [m.x + x * Math.cos(g) - y * v * Math.sin(g), m.y + x * Math.sin(g) + y * v * Math.cos(g)]; return { linhas: f.d.map(([a, b, d, e, w]) => { const p = new Path2D(); p.moveTo(...tr(a, b)); p.lineTo(...tr(d, e)); return { p, esp: w }; }), bolas: f.c.map(([x, y, r]) => [...tr(x, y), r]), rugas: f.r.map(([a, b, d, e]) => [...tr(a, b), ...tr(d, e)]) }; }
function solda(c, membros, maos = [], corpos = []) {
  c.lineCap = 'round'; c.lineJoin = 'round';
  for (const passo of [0, 1]) {
    c.strokeStyle = c.fillStyle = passo ? CORES.pele : CORES.tinta; const e = passo ? 0 : T * 2;
    for (const p of corpos) { c.lineWidth = e || 1; c.stroke(p); c.fill(p); }
    for (const m of [...membros, ...maos.flatMap((x) => x.linhas)]) { c.lineWidth = m.esp + e; c.stroke(m.p); }
    for (const [x, y, r] of maos.flatMap((q) => q.bolas)) { c.beginPath(); c.arc(x, y, r + e / 2, 0, 7); c.fill(); }
  }
  for (const [a, b, d, e] of maos.flatMap((x) => x.rugas)) traco(c, [a, b, (a + d) / 2, (b + e) / 2, d, e], [9, 11, 4]);
}
function pe(p, lado) { const g = rad(p.giro), q = new Path2D(); q.ellipse(p.x + lado * 26 * Math.cos(g), p.y + 14, 86, 42, g, 0, 7); return q; }

const EFEITOS = {
  raios(c) { c.fillStyle = CORES.amarelo; c.fill(C('raios', RAIOS)); },
  suor(c, t) { for (const [x, y, s, f] of [[150, 230, 1.3, 0], [70, 340, 1, 0.4], [930, 190, 1.2, 0.7]]) { const k = (t * 1.3 + f) % 1; c.save(); c.globalAlpha *= 1 - k * 0.7; c.translate(x, y + k * 60 - 20); c.scale(s, s); c.beginPath(); c.moveTo(0, -40); c.bezierCurveTo(34, 6, 24, 34, 0, 34); c.bezierCurveTo(-24, 34, -34, 6, 0, -40); c.fillStyle = '#8fd3ff'; c.fill(); c.lineWidth = 11; c.strokeStyle = CORES.tinta; c.stroke(); c.restore(); } },
  raiva(c, t) { c.save(); c.translate(930, 160); const s = 1 + 0.08 * Math.sin(t * 12); c.scale(s, s); c.strokeStyle = CORES.laranja; c.lineWidth = 22; c.lineCap = 'round'; for (let i = 0; i < 4; i++) { c.rotate(Math.PI / 2); c.beginPath(); c.moveTo(18, 58); c.quadraticCurveTo(18, 18, 58, 18); c.stroke(); } c.restore(); },
  pergunta(c, t) { c.save(); c.translate(985, 150 + 6 * Math.sin(t * 3)); c.rotate(0.08); const p = new Path2D('M0 -104C78 -104 122 -62 122 -6C122 52 74 88 8 88C-2 88 -14 87 -24 85L-72 122L-64 70C-104 50 -122 26 -122 -8C-122 -64 -78 -104 0 -104Z'); c.lineWidth = 30; c.lineJoin = 'round'; c.strokeStyle = CORES.tinta; c.stroke(p); c.fillStyle = CORES.amarelo; c.fill(p); c.strokeStyle = CORES.tinta; c.lineWidth = 27; c.lineCap = 'round'; c.beginPath(); c.moveTo(-36, -36); c.bezierCurveTo(-30, -78, 40, -76, 38, -34); c.bezierCurveTo(36, -8, 0, -8, 0, 18); c.stroke(); c.beginPath(); c.arc(0, 54, 16, 0, 7); c.fillStyle = CORES.tinta; c.fill(); c.restore(); },
  velocidade(c, t) { c.strokeStyle = CORES.amarelo; c.lineCap = 'round'; for (let i = 0; i < 4; i++) { const k = (t * 3 + i * 0.27) % 1; c.lineWidth = 18 - i * 2; c.globalAlpha = 1 - k; c.beginPath(); c.moveTo(60 - k * 90, 880 + i * 120); c.lineTo(-110 - k * 160, 880 + i * 120); c.stroke(); } c.globalAlpha = 1; },
};
function lupa(c, m) { c.save(); c.translate(m.x, m.y); c.rotate(rad(m.giro)); c.lineCap = 'round'; c.strokeStyle = CORES.tinta; c.lineWidth = 58; c.beginPath(); c.moveTo(-20, 0); c.lineTo(130, 0); c.stroke(); c.strokeStyle = CORES.laranja; c.lineWidth = 26; c.stroke(); c.beginPath(); c.arc(258, 0, 122, 0, 7); c.fillStyle = 'rgba(190,225,255,.28)'; c.fill(); c.strokeStyle = CORES.tinta; c.lineWidth = 50; c.stroke(); c.strokeStyle = CORES.amarelo; c.lineWidth = 18; c.stroke(); c.strokeStyle = '#fff'; c.lineWidth = 12; c.beginPath(); c.arc(258, 0, 82, 1.9, 2.8); c.stroke(); c.restore(); }

const CASACO = '#d9974a', CASACO_ESC = '#b87632', CASACO_CLARO = '#eab169';
function manga(c, q) { const n = Math.hypot(q.m.x - (q.m.x < 545 ? 446 : 654), q.m.y - 812) * 0.8; c.save(); c.lineCap = 'butt'; c.setLineDash([n + 12, 9999]); c.strokeStyle = CORES.tinta; c.lineWidth = 134; c.stroke(q.b.p); c.beginPath(); c.arc(...q.o, 67, 0, 7); c.fillStyle = CORES.tinta; c.fill(); c.setLineDash([n, 9999]); c.strokeStyle = CASACO; c.lineWidth = 98; c.stroke(q.b.p); if (n > 60) { c.setLineDash([26, 9999]); c.lineDashOffset = -(n - 40); c.strokeStyle = CASACO_ESC; c.stroke(q.b.p); c.lineDashOffset = 0; } c.beginPath(); c.arc(...q.o, 49, 0, 7); c.fillStyle = CASACO; c.fill(); c.restore(); }
// sobretudo de detetive: camisa, gravata azul, gola larga, cinto e botões
function jaleco(c, M) { c.save(); c.transform(M.a, M.b, M.c, M.d, M.e, M.f); c.lineJoin = c.lineCap = 'round'; c.strokeStyle = CORES.tinta; c.lineWidth = 19;
  c.fillStyle = '#ffffff'; c.fill(new Path2D('M474 748L550 970L628 748Z'));
  c.fillStyle = CORES.azul; const g = new Path2D('M528 800L574 800L566 836L584 930L550 968L518 930L536 836Z'); c.fill(g); c.lineWidth = 11; c.stroke(g); c.lineWidth = 19;
  const e = new Path2D('M440 742C398 830 362 980 346 1216C420 1240 520 1240 566 1230L566 960L484 742Z'), d = new Path2D('M660 742C700 830 734 980 752 1216C690 1240 610 1240 520 1230L528 960L616 742Z');
  for (const p of [d, e]) { c.fillStyle = CASACO; c.fill(p); c.stroke(p); }
  c.fillStyle = CASACO_CLARO; for (const p of [new Path2D('M484 742L560 960L446 900L474 858L420 828Z'), new Path2D('M616 742L544 960L652 900L624 858L680 828Z')]) { c.fill(p); c.lineWidth = 14; c.stroke(p); }
  c.fillStyle = CASACO_ESC; const ci = new Path2D('M370 1034C450 1056 640 1056 726 1034L731 1090C640 1112 450 1112 363 1090Z'); c.fill(ci); c.lineWidth = 15; c.stroke(ci);
  c.fillStyle = CORES.amarelo; c.beginPath(); c.roundRect(506, 1036, 84, 78, 12); c.fill(); c.stroke(); c.fillStyle = CASACO_ESC; c.beginPath(); c.roundRect(530, 1058, 36, 34, 5); c.fill(); c.lineWidth = 10; c.stroke();
  c.fillStyle = CORES.tinta; for (const [x, y] of [[494, 998], [604, 998], [494, 1160], [604, 1160]]) { c.beginPath(); c.arc(x, y, 13, 0, 7); c.fill(); }
  c.lineWidth = 12; for (const p of ['M392 1150L452 1140', 'M706 1150L650 1140']) c.stroke(new Path2D(p)); c.restore(); }
function chapeu(c) { c.save(); c.translate(HX, HY); c.rotate(rad(HG)); c.scale(HS, HS); c.lineJoin = c.lineCap = 'round'; c.strokeStyle = CORES.tinta; c.lineWidth = 44;
  const copa = new Path2D('M-250 20C-262 -90 -236 -214 -176 -250C-120 -282 -60 -236 0 -232C62 -236 124 -282 178 -248C236 -210 260 -90 250 20Z'), aba = new Path2D('M-450 14C-410 -40 -290 -10 -250 -22C-120 22 120 22 250 -22C290 -10 410 -40 450 14C400 92 220 118 0 118C-220 118 -400 92 -450 14Z');
  c.stroke(copa); c.stroke(aba); c.fillStyle = CASACO; c.fill(copa);
  c.save(); c.clip(copa); c.fillStyle = CASACO_ESC; c.fill(new Path2D('M60 -260C130 -200 150 -80 130 60H300V-300Z')); c.fillStyle = CORES.azul; c.fill(new Path2D('M-290 -84C-120 -44 120 -44 290 -84V60H-290Z')); c.restore();
  c.lineWidth = 16; c.stroke(new Path2D('M-256 -78C-120 -44 120 -44 256 -78')); c.stroke(new Path2D('M-60 -214C-30 -170 30 -170 60 -214'));
  c.fillStyle = CASACO; c.fill(aba); c.save(); c.clip(aba); c.fillStyle = CASACO_ESC; c.fill(new Path2D('M-460 60C-250 100 250 100 460 60V140H-460Z')); c.restore(); c.lineWidth = 18; c.stroke(new Path2D('M-250 -22C-120 22 120 22 250 -22')); c.restore(); }
/** Desenha nas unidades do original (1080 de largura). Quem chama posiciona e dimensiona. */
function desenhar(c, p, { t = 0, corpo = true, mancha = false, efeitos = true } = {}) {
  c.save(); if (mancha) { c.fillStyle = CORES.laranja; c.fill(C('mancha', MANCHA)); }
  if (efeitos && p.efeito) { c.save(); EFEITOS[p.efeito]?.(c, t); c.restore(); }
  const s = p.corpo.estica, M = new DOMMatrix().translate(0, p.corpo.y).translate(545, 1090).rotate(p.corpo.giro).scale(2 - s, s).translate(-545, -1090);
  const tp = (x, y) => { const q = M.transformPoint({ x, y }); return [q.x, q.y]; }, aplicar = (d) => { const q = new Path2D(); q.addPath(new Path2D(d), M); return q; };
  const gira = (x, y, g, f) => { c.save(); c.translate(x, y); c.rotate(rad(g)); c.translate(-x, -y); f(); c.restore(); };
  // braços presos ao tronco: acompanham a inclinação do corpo
  const bracos = [['E', p.maoE, -1, 446, 812], ['D', p.maoD, 1, 654, 814]].map(([l, m, sinal, ox, oy]) => { const [X, Y] = tp(ox, oy + (m.frente >= 0.5 ? 40 : 0)), [mx, my] = tp(m.x, m.y), n = { ...m, x: mx, y: my, giro: m.giro + p.corpo.giro }; return { m: n, b: membro(X, Y, n, 86), o: [X, Y], h: mao(n, sinal) }; });
  if (corpo) {
    const tras = bracos.filter((q) => q.m.frente < 0.5), tr = aplicar('M446 742C408 830 384 950 392 1046C430 1100 660 1100 706 1046C712 950 690 830 654 742Z'), [ax, ay] = tp(474, 1040), [bx, by] = tp(622, 1040);
    solda(c, [membro(ax, ay, { x: p.peE.x, y: p.peE.y - 26, dobra: 12 }, 94), membro(bx, by, { x: p.peD.x, y: p.peD.y - 26, dobra: -12 }, 94), ...tras.map((q) => q.b)], tras.map((q) => q.h), [tr, pe(p.peE, -1), pe(p.peD, 1)]);
    c.save(); c.clip(tr); c.fillStyle = CORES.sombra; const [sx, sy] = tp(560, 744); c.beginPath(); c.ellipse(sx, sy, 195, 72, 0.04, 0, 7); c.fill(); c.restore();
    jaleco(c, M); for (const q of tras) manga(c, q);
  }
  c.save(); c.transform(M.a, M.b, M.c, M.d, M.e, M.f);
  c.save(); c.translate(p.cabeca.x, p.cabeca.y);
  gira(545, 760, p.cabeca.giro, () => {
    const h = C('cab', CABECA); c.lineJoin = 'round'; c.strokeStyle = CORES.tinta; c.lineWidth = T * 2; c.stroke(h); c.fillStyle = CORES.sombra; c.fill(h);
    c.save(); c.clip(h); c.fillStyle = CORES.pele; c.fill(new Path2D('M0 0H1080V480C905 560 850 640 800 672C700 735 590 752 500 750C420 748 350 728 290 694L60 830L0 800Z')); c.restore();
    olho(c, p.olhoE, 'E'); olho(c, p.olhoD, 'D'); traco(c, p.sobE.p, p.sobE.w.map((w) => w * 1.2)); traco(c, p.sobD.p, p.sobD.w.map((w) => w * 1.18)); boca(c, p.boca);
    if (p.ruga > 0.4) { traco(c, [322, 576, 345, 584, 371, 586], [5, 9, 6]); traco(c, [759, 517, 782, 508, 801, 487], [6, 9, 4]); }
    chapeu(c);
  });
  c.restore();
  c.restore();
  if (corpo) for (const q of bracos.filter((x) => x.m.frente >= 0.5)) { if (p.objeto === 'lupa' && q.m.forma === 'punho') lupa(c, q.m); solda(c, [q.b], [q.h]); manga(c, q); }
  c.restore();
}
/** Encaixa o personagem em um retângulo da tela. */
function encaixar(c, p, x, y, w, h, o = {}) { const B = o.caixa || CAIXA, e = Math.min(w / B.w, h / B.h); c.save(); c.translate(x + (w - B.w * e) / 2, y + (h - B.h * e)); c.scale(e, e); c.translate(-B.x, -B.y); desenhar(c, p, o); c.restore(); }
return{CORES,poseDe,desenhar,animar}})();
