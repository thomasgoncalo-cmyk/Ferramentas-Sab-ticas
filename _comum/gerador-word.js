/* =====================================================================
   GERADOR DE WORD (.docx), versão 1.1
   Transforma o relatório que está na tela (a mesma prévia usada para o
   PDF) em um documento do Word editável: títulos com os estilos
   "Título 1" e "Título 2", tabelas de verdade, figuras como imagens e
   legendas com o estilo "Legenda". Tudo acontece no navegador, sem
   internet e sem enviar nada a servidor.
   Este bloco é igual em todas as ferramentas. A cópia de referência fica
   em _comum/gerador-word.js no repositório.
   Uso: GeradorWord.baixar(elementoDoRelatorio, "nome-do-arquivo", "Título")
        devolve uma Promise.
   1.1 (Guia SODA): uma figura pode pedir altura máxima maior que 14 cm com o
   atributo data-altura-cm. Sem ele, o resultado é igual ao da versão 1.0,
   que continua dentro dos Guias SSM, SCA, CSH, VFT e Drama Theory.
   ===================================================================== */
var GeradorWord = (function(){
  "use strict";
  // Página A4 com margens da ABNT (3 cm em cima e à esquerda, 2 cm embaixo e à direita)
  var PAG_L = 11906, PAG_A = 16838, M_SUP = 1701, M_ESQ = 1701, M_DIR = 1134, M_INF = 1134;
  var LARG_TEXTO = PAG_L - M_ESQ - M_DIR;            // 9071 (16 cm), em vigésimos de ponto
  var CM_EMU = 360000, LARG_FIG_CM = 16, ALT_FIG_CM = 14;
  var BLOCOS = {P:1,DIV:1,SECTION:1,ARTICLE:1,H1:1,H2:1,H3:1,H4:1,H5:1,H6:1,TABLE:1,UL:1,OL:1,DL:1,DT:1,DD:1,LI:1,FIGURE:1,FIGCAPTION:1,IMG:1,svg:1,SVG:1,PRE:1,BLOCKQUOTE:1};

  /* ---------- pequenas ferramentas ---------- */
  function xml(t){
    return String(t).replace(/[\u0000-\u0008\u000B\u000C\u000E-\u001F￾￿]/g, "")
      .replace(/&/g,"&amp;").replace(/</g,"&lt;").replace(/>/g,"&gt;").replace(/"/g,"&quot;");
  }
  function utf8(t){ return new TextEncoder().encode(t); }
  function temClasse(e, c){ return e.classList && e.classList.contains(c); }
  function dentroDe(e, c){ while (e){ if (temClasse(e, c)) return true; e = e.parentNode; } return false; }
  function corHex(css){
    var m = /rgba?\((\d+),\s*(\d+),\s*(\d+)(?:,\s*([\d.]+))?\)/.exec(css || "");
    if (!m || (m[4] !== undefined && parseFloat(m[4]) < 0.1)) return null;
    return [m[1],m[2],m[3]].map(function(n){ return ("0" + (+n).toString(16)).slice(-2); }).join("").toUpperCase();
  }
  function quaseCor(hex, minimo){        // true se a cor é clara (fundo) ou escura (texto) demais para valer a pena
    var r = parseInt(hex.substr(0,2),16), g = parseInt(hex.substr(2,2),16), b = parseInt(hex.substr(4,2),16);
    return minimo ? (r > 250 && g > 250 && b > 250) : (r < 70 && g < 70 && b < 70);
  }

  /* ---------- ZIP (o .docx é um arquivo zip), sem compressão ---------- */
  var TAB_CRC = (function(){ var t = [], c, n, k; for (n = 0; n < 256; n++){ c = n; for (k = 0; k < 8; k++) c = c & 1 ? 0xEDB88320 ^ (c >>> 1) : c >>> 1; t[n] = c >>> 0; } return t; })();
  function crc32(b){ var c = 0xFFFFFFFF; for (var i = 0; i < b.length; i++) c = TAB_CRC[(c ^ b[i]) & 255] ^ (c >>> 8); return (c ^ 0xFFFFFFFF) >>> 0; }
  function zip(arquivos){
    var partes = [], central = [], pos = 0;
    function cab(n){ return new DataView(new ArrayBuffer(n)); }
    arquivos.forEach(function(a){
      var nome = utf8(a.nome), dados = typeof a.dados === "string" ? utf8(a.dados) : a.dados, crc = crc32(dados);
      var h = cab(30);
      h.setUint32(0,0x04034b50,true); h.setUint16(4,20,true); h.setUint16(6,0x0800,true); h.setUint16(8,0,true);
      h.setUint16(10,0,true); h.setUint16(12,0x5921,true); h.setUint32(14,crc,true);
      h.setUint32(18,dados.length,true); h.setUint32(22,dados.length,true); h.setUint16(26,nome.length,true); h.setUint16(28,0,true);
      partes.push(new Uint8Array(h.buffer), nome, dados);
      var c = cab(46);
      c.setUint32(0,0x02014b50,true); c.setUint16(4,20,true); c.setUint16(6,20,true); c.setUint16(8,0x0800,true); c.setUint16(10,0,true);
      c.setUint16(12,0,true); c.setUint16(14,0x5921,true); c.setUint32(16,crc,true); c.setUint32(20,dados.length,true); c.setUint32(24,dados.length,true);
      c.setUint16(28,nome.length,true); c.setUint32(42,pos,true);
      central.push(new Uint8Array(c.buffer), nome);
      pos += 30 + nome.length + dados.length;
    });
    var tam = 0; central.forEach(function(p){ tam += p.length; });
    var fim = cab(22);
    fim.setUint32(0,0x06054b50,true); fim.setUint16(8,arquivos.length,true); fim.setUint16(10,arquivos.length,true);
    fim.setUint32(12,tam,true); fim.setUint32(16,pos,true);
    return new Blob(partes.concat(central, [new Uint8Array(fim.buffer)]), {type:"application/vnd.openxmlformats-officedocument.wordprocessingml.document"});
  }

  /* ---------- figuras: cada imagem ou desenho vira um PNG ---------- */
  function dataUrlParaBytes(url){
    var b = atob(url.split(",")[1]), u = new Uint8Array(b.length);
    for (var i = 0; i < b.length; i++) u[i] = b.charCodeAt(i);
    return u;
  }
  function prepararFigura(e){
    return new Promise(function(ok){
      var caixa = e.getBoundingClientRect(), src;
      if (e.tagName.toLowerCase() === "svg"){
        var copia = e.cloneNode(true);
        if (!copia.getAttribute("xmlns")) copia.setAttribute("xmlns","http://www.w3.org/2000/svg");
        src = "data:image/svg+xml;charset=utf-8," + encodeURIComponent(new XMLSerializer().serializeToString(copia));
      } else src = e.currentSrc || e.src;
      var vb = e.viewBox && e.viewBox.baseVal;
      var img = new Image();
      img.onload = function(){
        var w = img.naturalWidth || (vb && vb.width) || caixa.width || 600;
        var h = img.naturalHeight || (vb && vb.height) || caixa.height || 400;
        if (caixa.width > 0 && caixa.height > 0) h = w * caixa.height / caixa.width;   // mantém a proporção vista na tela
        var escala = Math.min(4, 1800 / w);                                            // boa resolução para impressão
        var cv = document.createElement("canvas");
        cv.width = Math.round(w * escala); cv.height = Math.round(h * escala);
        var ctx = cv.getContext("2d"); ctx.fillStyle = "#fff"; ctx.fillRect(0, 0, cv.width, cv.height);
        try {
          ctx.drawImage(img, 0, 0, cv.width, cv.height);
          ok({bytes: dataUrlParaBytes(cv.toDataURL("image/png")), w: cv.width, h: cv.height, alt: e.getAttribute("alt") || e.getAttribute("aria-label") || "Figura"});
        } catch(err){ ok(null); }
      };
      img.onerror = function(){ ok(null); };
      img.src = src;
    });
  }

  /* ---------- montagem do documento ---------- */
  function Montador(figuras){
    this.figuras = figuras; this.corpo = []; this.links = []; this.imagens = []; this.idFig = 0;
  }
  Montador.prototype.estiloDe = function(e){
    var t = e.tagName.toUpperCase();
    if (t === "H1") return "Title";
    if (t === "H2") return dentroDe(e, "sumario") ? "TituloSumario" : "Heading1";
    if (t === "H3") return "Heading2";
    if (t === "H4" || t === "H5" || t === "H6") return "Heading3";
    if (temClasse(e,"titulo-tab") || temClasse(e,"legenda-fig") || t === "FIGCAPTION") return "Caption";
    if (temClasse(e,"sub") && dentroDe(e,"capa")) return "Subtitle";
    if (temClasse(e,"explicacao")) return "Explicacao";
    if (temClasse(e,"rodape-rel")) return "Rodape";
    if (temClasse(e,"ref")) return "Referencia";
    if (t === "P" && /^(Figura|Tabela|Quadro) \d+:/.test((e.textContent || "").trim())) return "Caption";
    if (t === "DT") return "Termo";
    if (t === "DD") return "Definicao";
    return null;
  };
  // Pedaços de texto (com negrito, itálico, cor e links) de um elemento
  Montador.prototype.trechos = function(no, lista){
    var self = this;
    lista = lista || [];
    Array.prototype.forEach.call(no.childNodes, function(f){
      if (f.nodeType === 3){
        var pai = f.parentNode, cs = getComputedStyle(pai), txt = f.nodeValue;
        var pre = /pre/.test(cs.whiteSpace);
        if (!pre) txt = txt.replace(/\s+/g, " ");
        if (!txt) return;
        var cor = corHex(cs.color);
        var link = null, p = pai;
        while (p && p !== no.ownerDocument.body){ if (p.tagName === "A" && /^https?:/.test(p.getAttribute("href") || "")){ link = p.href; break; } p = p.parentNode; }
        lista.push({t: txt, b: parseInt(cs.fontWeight,10) >= 600, i: cs.fontStyle === "italic",
          cor: cor && !quaseCor(cor) ? cor : null, link: link, pre: pre});
      } else if (f.nodeType === 1){
        if (getComputedStyle(f).display === "none") return;
        if (f.tagName === "BR") lista.push({br: true});
        else self.trechos(f, lista);
      }
    });
    return lista;
  };
  Montador.prototype.runs = function(lista, base){
    var self = this, saida = "", linkAtual = null, buf = "";
    // tira espaços do começo e do fim do parágrafo
    while (lista.length && !lista[0].br && !lista[0].pre && !(lista[0].t = lista[0].t.replace(/^\s+/,""))) lista.shift();
    while (lista.length && !lista[lista.length-1].br && !lista[lista.length-1].pre && !(lista[lista.length-1].t = lista[lista.length-1].t.replace(/\s+$/,""))) lista.pop();
    function fechaLink(){ if (linkAtual !== null){ saida += buf + "</w:hyperlink>"; buf = ""; linkAtual = null; } }
    lista.forEach(function(x){
      if (x.br){ fechaLink(); saida += "<w:r><w:br/></w:r>"; return; }
      var rpr = "";
      if (x.link) rpr += '<w:rStyle w:val="Hyperlink"/>';
      if (x.b && !(base && base.b)) rpr += "<w:b/>";
      if (x.i && !(base && base.i)) rpr += "<w:i/>";
      if (x.cor && !x.link) rpr += '<w:color w:val="' + x.cor + '"/>';
      var partes = x.t.split("\n"), r = "";
      partes.forEach(function(p, k){
        if (k) r += "<w:br/>";
        if (p) r += '<w:t xml:space="preserve">' + xml(p) + "</w:t>";
      });
      r = "<w:r>" + (rpr ? "<w:rPr>" + rpr + "</w:rPr>" : "") + r + "</w:r>";
      if (x.link){
        if (linkAtual !== x.link){ fechaLink(); self.links.push(x.link); linkAtual = x.link; buf = '<w:hyperlink r:id="rIdL' + self.links.length + '" w:history="1">'; }
        buf += r;
      } else { fechaLink(); saida += r; }
    });
    fechaLink();
    return saida;
  };
  Montador.prototype.paragrafo = function(estilo, conteudo, extra){
    // texto com quebras de linha não fica justificado (evita linhas esticadas)
    if (conteudo.indexOf("<w:br/>") >= 0 && !/<w:jc /.test(extra || "")) extra = (extra || "") + '<w:jc w:val="left"/>';
    var ppr = (estilo ? '<w:pStyle w:val="' + estilo + '"/>' : "") + (extra || "");
    return "<w:p>" + (ppr ? "<w:pPr>" + ppr + "</w:pPr>" : "") + conteudo + "</w:p>";
  };
  Montador.prototype.alinhamento = function(e){
    var a = getComputedStyle(e).textAlign;
    return a === "center" ? '<w:jc w:val="center"/>' : a === "right" || a === "end" ? '<w:jc w:val="right"/>' : "";
  };
  Montador.prototype.figura = function(e, emTabela){
    var f = this.figuras.get(e);
    if (!f) return this.paragrafo(null, '<w:r><w:t>[figura não disponível]</w:t></w:r>');
    var maxL = emTabela ? 7 : LARG_FIG_CM, cmL = maxL, cmA = cmL * f.h / f.w;
    var maxA = Math.min(22, parseFloat(e.getAttribute("data-altura-cm")) || ALT_FIG_CM);
    if (cmA > maxA){ cmA = maxA; cmL = cmA * f.w / f.h; }
    var cx = Math.round(cmL * CM_EMU), cy = Math.round(cmA * CM_EMU), id = ++this.idFig;
    this.imagens.push(f.bytes);
    var rid = "rIdI" + this.imagens.length;
    var d = '<w:r><w:drawing><wp:inline distT="0" distB="0" distL="0" distR="0"><wp:extent cx="' + cx + '" cy="' + cy + '"/>' +
      '<wp:docPr id="' + id + '" name="Figura ' + id + '" descr="' + xml(f.alt) + '"/>' +
      '<wp:cNvGraphicFramePr><a:graphicFrameLocks xmlns:a="http://schemas.openxmlformats.org/drawingml/2006/main" noChangeAspect="1"/></wp:cNvGraphicFramePr>' +
      '<a:graphic xmlns:a="http://schemas.openxmlformats.org/drawingml/2006/main"><a:graphicData uri="http://schemas.openxmlformats.org/drawingml/2006/picture">' +
      '<pic:pic xmlns:pic="http://schemas.openxmlformats.org/drawingml/2006/picture"><pic:nvPicPr><pic:cNvPr id="' + id + '" name="imagem' + id + '.png"/><pic:cNvPicPr/></pic:nvPicPr>' +
      '<pic:blipFill><a:blip r:embed="' + rid + '"/><a:stretch><a:fillRect/></a:stretch></pic:blipFill>' +
      '<pic:spPr><a:xfrm><a:off x="0" y="0"/><a:ext cx="' + cx + '" cy="' + cy + '"/></a:xfrm><a:prstGeom prst="rect"><a:avLst/></a:prstGeom></pic:spPr></pic:pic>' +
      '</a:graphicData></a:graphic></wp:inline></w:drawing></w:r>';
    return this.paragrafo("Figura", d);
  };
  Montador.prototype.tabela = function(t){
    var self = this, linhas = Array.prototype.slice.call(t.rows);
    if (!linhas.length) return "";
    // largura das colunas: a linha com mais células, medida na tela
    var nCols = 0, ref = null;
    linhas.forEach(function(l){
      var n = 0; Array.prototype.forEach.call(l.cells, function(c){ n += c.colSpan || 1; });
      if (n > nCols) nCols = n;
      if (!ref && l.cells.length === n && n === nCols) ref = l;
    });
    linhas.forEach(function(l){ if (l.cells.length === nCols && !ref) ref = l; });
    var largs = [], total = 0;
    for (var k = 0; k < nCols; k++){ var w = ref && ref.cells[k] ? ref.cells[k].getBoundingClientRect().width : 1; largs.push(w || 1); total += w || 1; }
    var pequena = parseFloat(getComputedStyle(t).fontSize) < 12.5;   // 9 pt na tela
    // largura mínima: a maior palavra da coluna precisa caber sem ser quebrada no meio
    var minimos = [];
    for (k = 0; k < nCols; k++) minimos.push(420);
    linhas.forEach(function(l){
      var c0 = 0;
      Array.prototype.forEach.call(l.cells, function(c){
        if ((c.colSpan || 1) === 1){
          var maior = 0; (c.textContent || "").split(/\s+/).forEach(function(p){ if (p.length > maior) maior = p.length; });
          var bold = c.tagName === "TH" || parseInt(getComputedStyle(c).fontWeight, 10) >= 600;
          minimos[c0] = Math.max(minimos[c0], Math.min(1700, Math.round(maior * (pequena ? 92 : 102) * (bold ? 1.08 : 1)) + 200));
        }
        c0 += c.colSpan || 1;
      });
    });
    largs = largs.map(function(w){ return w / total * LARG_TEXTO; });
    for (var volta = 0; volta < 4; volta++){
      var falta = 0, folga = 0;
      largs.forEach(function(w, j){ if (w < minimos[j]) falta += minimos[j] - w; else folga += w - minimos[j]; });
      if (falta <= 0 || folga <= 0) break;
      var fator = Math.min(1, falta / folga);
      largs = largs.map(function(w, j){ return w < minimos[j] ? minimos[j] : w - (w - minimos[j]) * fator; });
    }
    largs = largs.map(function(w){ return Math.round(w); });
    var soma = largs.reduce(function(a,b){ return a+b; }, 0);
    largs[largs.length-1] += LARG_TEXTO - soma;
    var borda = 'w:val="single" w:sz="4" w:space="0" w:color="999999"';
    var s = '<w:tbl><w:tblPr><w:tblStyle w:val="TabelaRelatorio"/><w:tblW w:w="' + LARG_TEXTO + '" w:type="dxa"/>' +
      '<w:tblBorders><w:top ' + borda + '/><w:left ' + borda + '/><w:bottom ' + borda + '/><w:right ' + borda + '/><w:insideH ' + borda + '/><w:insideV ' + borda + '/></w:tblBorders>' +
      '<w:tblLayout w:type="fixed"/><w:tblCellMar><w:left w:w="80" w:type="dxa"/><w:right w:w="80" w:type="dxa"/></w:tblCellMar><w:tblLook w:val="04A0" w:firstRow="1" w:lastRow="0" w:firstColumn="0" w:lastColumn="0" w:noHBand="0" w:noVBand="1"/></w:tblPr><w:tblGrid>';
    largs.forEach(function(w){ s += '<w:gridCol w:w="' + w + '"/>'; });
    s += "</w:tblGrid>";
    linhas.forEach(function(l){
      var cabecalho = l.parentNode && l.parentNode.tagName === "THEAD";
      s += "<w:tr><w:trPr><w:cantSplit/>" + (cabecalho ? "<w:tblHeader/>" : "") + "</w:trPr>";
      var col = 0;
      Array.prototype.forEach.call(l.cells, function(c){
        var span = c.colSpan || 1, w = 0;
        for (var j = col; j < col + span && j < largs.length; j++) w += largs[j];
        col += span;
        var fundo = corHex(getComputedStyle(c).backgroundColor);
        if (!fundo || quaseCor(fundo, true)) fundo = corHex(getComputedStyle(l).backgroundColor);
        var tcpr = '<w:tcW w:w="' + w + '" w:type="dxa"/>' + (span > 1 ? '<w:gridSpan w:val="' + span + '"/>' : "") +
          (fundo && !quaseCor(fundo, true) ? '<w:shd w:val="clear" w:color="auto" w:fill="' + fundo + '"/>' : "");
        var dentro = self.blocos(c, {estiloTexto: pequena ? "TextoTabelaPequeno" : "TextoTabela", emTabela: true});
        if (!/<\/w:p>$/.test(dentro)) dentro += self.paragrafo(pequena ? "TextoTabelaPequeno" : "TextoTabela", "");
        s += "<w:tc><w:tcPr>" + tcpr + "</w:tcPr>" + dentro + "</w:tc>";
      });
      s += "</w:tr>";
    });
    return s + "</w:tbl>" + this.paragrafo("Espaco", "");
  };
  // Percorre um elemento e devolve o XML dos parágrafos, tabelas e figuras que ele contém
  Montador.prototype.blocos = function(raiz, ctx){
    var self = this, saida = "", soltos = [];
    ctx = ctx || {};
    function descarregar(){
      if (!soltos.length) return;
      var lista = [], tem = false, falso = {childNodes: soltos, ownerDocument: raiz.ownerDocument};
      self.trechos(falso, lista);
      lista.forEach(function(x){ if (x.br || /\S/.test(x.t)) tem = true; });
      if (tem) saida += self.paragrafo(ctx.estiloTexto || null, self.runs(lista), dentroDe(raiz,"capa") ? '<w:spacing w:after="0"/><w:jc w:val="center"/>' : self.alinhamento(raiz));
      soltos = [];
    }
    Array.prototype.forEach.call(raiz.childNodes, function(f){
      if (f.nodeType === 3){ soltos.push(f); return; }
      if (f.nodeType !== 1) return;
      var nome = f.tagName, NOME = nome.toUpperCase();
      if (getComputedStyle(f).display === "none" || temClasse(f, "nao-imprimir") || temClasse(f, "nao-word")) return;
      if (!BLOCOS[nome] && !BLOCOS[NOME]){ soltos.push(f); return; }
      descarregar();
      if (NOME === "IMG" || NOME === "SVG"){ saida += self.figura(f, ctx.emTabela); return; }
      if (NOME === "TABLE"){ saida += self.tabela(f); return; }
      if (NOME === "UL" || NOME === "OL"){
        var n = 0;
        Array.prototype.forEach.call(f.children, function(li){
          if (li.tagName !== "LI") return;
          n++;
          var marca = NOME === "OL" ? n + "." : "•";
          saida += self.paragrafo(ctx.estiloTexto ? ctx.estiloTexto : "ItemLista",
            '<w:r><w:t xml:space="preserve">' + marca + '</w:t></w:r><w:r><w:tab/></w:r>' + self.runs(self.trechos(li)));
        });
        return;
      }
      var estilo = self.estiloDe(f);
      var temBloco = Array.prototype.some.call(f.children, function(c){ return BLOCOS[c.tagName] || BLOCOS[c.tagName.toUpperCase()]; });
      if (temBloco){
        saida += self.blocos(f, ctx);
      } else {
        var lista = self.trechos(f), tem = false;
        lista.forEach(function(x){ if (x.br || /\S/.test(x.t)) tem = true; });
        if (tem || estilo){
          var base = estilo === "Termo" || /^Heading|Title|TituloSumario/.test(estilo || "") ? {b:true} : estilo === "Explicacao" ? {i:true} : null;
          var extra = dentroDe(f, "capa") && !estilo ? '<w:spacing w:after="0"/><w:jc w:val="center"/>' : self.alinhamento(f);
          if (ctx.emTabela && !estilo) estilo = ctx.estiloTexto;
          saida += self.paragrafo(estilo || ctx.estiloTexto || null, self.runs(lista, base), extra);
        }
      }
      if (temClasse(f, "quebra")) saida += '<w:p><w:r><w:br w:type="page"/></w:r></w:p>';
    });
    descarregar();
    return saida;
  };

  /* ---------- partes fixas do .docx ---------- */
  var NS = 'xmlns:w="http://schemas.openxmlformats.org/wordprocessingml/2006/main" xmlns:r="http://schemas.openxmlformats.org/officeDocument/2006/relationships"';
  var FONTE = '<w:rFonts w:ascii="Times New Roman" w:hAnsi="Times New Roman" w:eastAsia="Times New Roman" w:cs="Times New Roman"/>';
  function estilo(tipo, id, nome, ppr, rpr, extra){
    return '<w:style w:type="' + tipo + '" w:styleId="' + id + '"' + (id === "Normal" ? ' w:default="1"' : "") + '><w:name w:val="' + nome + '"/>' +
      (id !== "Normal" && tipo === "paragraph" ? '<w:basedOn w:val="Normal"/>' : "") + (extra || "") + '<w:qFormat/>' +
      (ppr ? "<w:pPr>" + ppr + "</w:pPr>" : "") + (rpr ? "<w:rPr>" + rpr + "</w:rPr>" : "") + "</w:style>";
  }
  function estilos(){
    return '<?xml version="1.0" encoding="UTF-8" standalone="yes"?><w:styles ' + NS + '>' +
      '<w:docDefaults><w:rPrDefault><w:rPr>' + FONTE + '<w:sz w:val="24"/><w:szCs w:val="24"/><w:lang w:val="pt-BR" w:eastAsia="pt-BR" w:bidi="ar-SA"/></w:rPr></w:rPrDefault>' +
      '<w:pPrDefault><w:pPr><w:spacing w:after="120" w:line="360" w:lineRule="auto"/></w:pPr></w:pPrDefault></w:docDefaults>' +
      estilo("paragraph","Normal","Normal","<w:jc w:val=\"both\"/>","") +
      estilo("paragraph","Title","Title",'<w:keepNext/><w:spacing w:before="3600" w:after="240" w:line="240" w:lineRule="auto"/><w:jc w:val="center"/>','<w:b/><w:sz w:val="40"/><w:szCs w:val="40"/>',"<w:next w:val=\"Normal\"/>") +
      estilo("paragraph","Subtitle","Subtitle",'<w:spacing w:after="1200"/><w:jc w:val="center"/>','<w:sz w:val="26"/><w:szCs w:val="26"/>',"<w:next w:val=\"Normal\"/>") +
      estilo("paragraph","Heading1","heading 1",'<w:keepNext/><w:keepLines/><w:pBdr><w:bottom w:val="single" w:sz="4" w:space="1" w:color="999999"/></w:pBdr><w:spacing w:before="480" w:after="160" w:line="240" w:lineRule="auto"/><w:jc w:val="left"/><w:outlineLvl w:val="0"/>','<w:b/><w:sz w:val="28"/><w:szCs w:val="28"/>',"<w:next w:val=\"Normal\"/>") +
      estilo("paragraph","Heading2","heading 2",'<w:keepNext/><w:keepLines/><w:spacing w:before="280" w:after="80" w:line="240" w:lineRule="auto"/><w:jc w:val="left"/><w:outlineLvl w:val="1"/>','<w:b/><w:sz w:val="24"/><w:szCs w:val="24"/>',"<w:next w:val=\"Normal\"/>") +
      estilo("paragraph","Heading3","heading 3",'<w:keepNext/><w:keepLines/><w:spacing w:before="200" w:after="60" w:line="240" w:lineRule="auto"/><w:jc w:val="left"/><w:outlineLvl w:val="2"/>','<w:b/><w:i/>',"<w:next w:val=\"Normal\"/>") +
      estilo("paragraph","TituloSumario","Título do sumário",'<w:keepNext/><w:spacing w:after="240"/><w:jc w:val="center"/>','<w:b/><w:sz w:val="28"/><w:szCs w:val="28"/>') +
      estilo("paragraph","Caption","caption",'<w:keepNext/><w:spacing w:before="200" w:after="80" w:line="240" w:lineRule="auto"/><w:jc w:val="left"/>','<w:b/><w:sz w:val="20"/><w:szCs w:val="20"/>') +
      estilo("paragraph","Figura","Figura",'<w:keepNext/><w:spacing w:before="160" w:after="0" w:line="240" w:lineRule="auto"/><w:jc w:val="center"/>',"") +
      estilo("paragraph","Explicacao","Explicação do método",'',"<w:i/><w:color w:val=\"333333\"/>") +
      estilo("paragraph","TextoTabela","Texto de tabela",'<w:spacing w:before="20" w:after="20" w:line="240" w:lineRule="auto"/><w:jc w:val="left"/>','<w:sz w:val="20"/><w:szCs w:val="20"/>') +
      estilo("paragraph","TextoTabelaPequeno","Texto de tabela pequena",'<w:spacing w:before="20" w:after="20" w:line="240" w:lineRule="auto"/><w:jc w:val="left"/>','<w:sz w:val="18"/><w:szCs w:val="18"/>') +
      estilo("paragraph","ItemLista","Item de lista",'<w:tabs><w:tab w:val="left" w:pos="426"/></w:tabs><w:spacing w:after="60"/><w:ind w:left="426" w:hanging="426"/><w:jc w:val="left"/>',"") +
      estilo("paragraph","Termo","Termo do glossário",'<w:keepNext/><w:spacing w:before="120" w:after="0"/><w:jc w:val="left"/>',"<w:b/>") +
      estilo("paragraph","Definicao","Definição do glossário",'<w:ind w:left="426"/>',"") +
      estilo("paragraph","Referencia","Referência",'<w:spacing w:after="160" w:line="240" w:lineRule="auto"/><w:jc w:val="left"/>',"") +
      estilo("paragraph","Rodape","Nota final",'<w:pBdr><w:top w:val="single" w:sz="4" w:space="4" w:color="CCCCCC"/></w:pBdr><w:spacing w:before="480" w:line="240" w:lineRule="auto"/><w:jc w:val="left"/>','<w:color w:val="555555"/><w:sz w:val="18"/><w:szCs w:val="18"/>') +
      estilo("paragraph","Espaco","Espaço depois de tabela",'<w:spacing w:after="120" w:line="240" w:lineRule="auto"/>','<w:sz w:val="12"/><w:szCs w:val="12"/>') +
      estilo("paragraph","Footer","footer",'<w:jc w:val="right"/><w:spacing w:after="0" w:line="240" w:lineRule="auto"/>','<w:sz w:val="20"/>') +
      '<w:style w:type="character" w:styleId="Hyperlink"><w:name w:val="Hyperlink"/><w:rPr><w:color w:val="1F4E79"/><w:u w:val="single"/></w:rPr></w:style>' +
      '<w:style w:type="table" w:styleId="TabelaRelatorio"><w:name w:val="Tabela do relatório"/><w:tblPr><w:tblCellMar><w:left w:w="80" w:type="dxa"/><w:right w:w="80" w:type="dxa"/></w:tblCellMar></w:tblPr></w:style>' +
      "</w:styles>";
  }
  function documento(corpo){
    return '<?xml version="1.0" encoding="UTF-8" standalone="yes"?><w:document ' + NS +
      ' xmlns:wp="http://schemas.openxmlformats.org/drawingml/2006/wordprocessingDrawing"><w:body>' + corpo +
      '<w:sectPr><w:footerReference w:type="default" r:id="rIdRodape"/><w:pgSz w:w="' + PAG_L + '" w:h="' + PAG_A + '"/>' +
      '<w:pgMar w:top="' + M_SUP + '" w:right="' + M_DIR + '" w:bottom="' + M_INF + '" w:left="' + M_ESQ + '" w:header="709" w:footer="567" w:gutter="0"/><w:titlePg/></w:sectPr></w:body></w:document>';
  }
  var RODAPE = '<?xml version="1.0" encoding="UTF-8" standalone="yes"?><w:ftr ' + NS + '><w:p><w:pPr><w:pStyle w:val="Footer"/></w:pPr>' +
    '<w:r><w:fldChar w:fldCharType="begin"/></w:r><w:r><w:instrText xml:space="preserve"> PAGE </w:instrText></w:r><w:r><w:fldChar w:fldCharType="separate"/></w:r><w:r><w:t>1</w:t></w:r><w:r><w:fldChar w:fldCharType="end"/></w:r></w:p></w:ftr>';

  function gerar(raiz, titulo){
    var lista = Array.prototype.slice.call(raiz.querySelectorAll("img, svg")).filter(function(e){
      return !(e.parentNode && e.parentNode.closest && e.parentNode.closest("svg"));   // só o desenho de fora
    });
    return Promise.all(lista.map(prepararFigura)).then(function(prontas){
      var figuras = new Map(); lista.forEach(function(e, i){ figuras.set(e, prontas[i]); });
      var m = new Montador(figuras);
      var corpo = m.blocos(raiz);
      var rels = '<?xml version="1.0" encoding="UTF-8" standalone="yes"?><Relationships xmlns="http://schemas.openxmlformats.org/package/2006/relationships">' +
        '<Relationship Id="rIdEstilos" Type="http://schemas.openxmlformats.org/officeDocument/2006/relationships/styles" Target="styles.xml"/>' +
        '<Relationship Id="rIdAjustes" Type="http://schemas.openxmlformats.org/officeDocument/2006/relationships/settings" Target="settings.xml"/>' +
        '<Relationship Id="rIdRodape" Type="http://schemas.openxmlformats.org/officeDocument/2006/relationships/footer" Target="footer1.xml"/>';
      m.links.forEach(function(u, i){ rels += '<Relationship Id="rIdL' + (i+1) + '" Type="http://schemas.openxmlformats.org/officeDocument/2006/relationships/hyperlink" Target="' + xml(u) + '" TargetMode="External"/>'; });
      m.imagens.forEach(function(b, i){ rels += '<Relationship Id="rIdI' + (i+1) + '" Type="http://schemas.openxmlformats.org/officeDocument/2006/relationships/image" Target="media/imagem' + (i+1) + '.png"/>'; });
      rels += "</Relationships>";
      var agora = new Date().toISOString().replace(/\.\d+Z$/, "Z");
      var arquivos = [
        {nome: "[Content_Types].xml", dados: '<?xml version="1.0" encoding="UTF-8" standalone="yes"?><Types xmlns="http://schemas.openxmlformats.org/package/2006/content-types">' +
          '<Default Extension="rels" ContentType="application/vnd.openxmlformats-package.relationships+xml"/><Default Extension="xml" ContentType="application/xml"/><Default Extension="png" ContentType="image/png"/>' +
          '<Override PartName="/word/document.xml" ContentType="application/vnd.openxmlformats-officedocument.wordprocessingml.document.main+xml"/>' +
          '<Override PartName="/word/styles.xml" ContentType="application/vnd.openxmlformats-officedocument.wordprocessingml.styles+xml"/>' +
          '<Override PartName="/word/settings.xml" ContentType="application/vnd.openxmlformats-officedocument.wordprocessingml.settings+xml"/>' +
          '<Override PartName="/word/footer1.xml" ContentType="application/vnd.openxmlformats-officedocument.wordprocessingml.footer+xml"/>' +
          '<Override PartName="/docProps/core.xml" ContentType="application/vnd.openxmlformats-package.core-properties+xml"/></Types>'},
        {nome: "_rels/.rels", dados: '<?xml version="1.0" encoding="UTF-8" standalone="yes"?><Relationships xmlns="http://schemas.openxmlformats.org/package/2006/relationships">' +
          '<Relationship Id="rId1" Type="http://schemas.openxmlformats.org/officeDocument/2006/relationships/officeDocument" Target="word/document.xml"/>' +
          '<Relationship Id="rId2" Type="http://schemas.openxmlformats.org/package/2006/relationships/metadata/core-properties" Target="docProps/core.xml"/></Relationships>'},
        {nome: "docProps/core.xml", dados: '<?xml version="1.0" encoding="UTF-8" standalone="yes"?><cp:coreProperties xmlns:cp="http://schemas.openxmlformats.org/package/2006/metadata/core-properties" xmlns:dc="http://purl.org/dc/elements/1.1/" xmlns:dcterms="http://purl.org/dc/terms/" xmlns:xsi="http://www.w3.org/2001/XMLSchema-instance">' +
          '<dc:title>' + xml(titulo || "Relatório") + '</dc:title><dc:language>pt-BR</dc:language><dcterms:created xsi:type="dcterms:W3CDTF">' + agora + '</dcterms:created></cp:coreProperties>'},
        {nome: "word/document.xml", dados: documento(corpo)},
        {nome: "word/styles.xml", dados: estilos()},
        {nome: "word/settings.xml", dados: '<?xml version="1.0" encoding="UTF-8" standalone="yes"?><w:settings ' + NS + '><w:defaultTabStop w:val="709"/><w:characterSpacingControl w:val="doNotCompress"/><w:compat><w:compatSetting w:name="compatibilityMode" w:uri="http://schemas.microsoft.com/office/word" w:val="15"/></w:compat></w:settings>'},
        {nome: "word/footer1.xml", dados: RODAPE},
        {nome: "word/_rels/document.xml.rels", dados: rels}
      ];
      m.imagens.forEach(function(b, i){ arquivos.push({nome: "word/media/imagem" + (i+1) + ".png", dados: b}); });
      return zip(arquivos);
    });
  }
  function baixar(raiz, nomeArquivo, titulo){
    return gerar(raiz, titulo).then(function(blob){
      var a = document.createElement("a");
      a.href = URL.createObjectURL(blob); a.download = (nomeArquivo || "relatorio") + ".docx";
      document.body.appendChild(a); a.click(); a.remove();
      setTimeout(function(){ URL.revokeObjectURL(a.href); }, 4000);
      return blob;
    });
  }
  return {gerar: gerar, baixar: baixar};
})();
