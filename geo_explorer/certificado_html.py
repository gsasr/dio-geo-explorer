"""Modelo HTML autônomo para impressão em A4."""

from html import escape

from .comandos import Certificado


def renderizar(certificado: Certificado) -> str:
    campos = {chave: escape(str(valor)) for chave, valor in certificado.items()}
    return f"""<!doctype html>
<html lang="pt-BR">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>Certificado fictício | Geo-Explorer</title>
<style>
  * {{ box-sizing: border-box }}
  body {{ margin: 0; padding: 2rem 1rem; background: #e8f0ee; color: #163930;
          font-family: system-ui, sans-serif }}
  main {{ max-width: 52rem; padding: clamp(1.5rem, 5vw, 4rem); margin: auto;
          border: 5px double #267462; background: #fff; text-align: center }}
  h1 {{ font-family: Georgia, serif; font-size: clamp(2rem, 5vw, 3.5rem) }}
  .nome {{ font: bold clamp(1.5rem, 4vw, 2.5rem) Georgia, serif; overflow-wrap: anywhere }}
  dl {{ display: flex; justify-content: center; flex-wrap: wrap; gap: 1.5rem; margin: 2rem 0 }}
  dt {{ font-weight: bold }}
  dd {{ margin: .25rem 0 0 }}
  code {{ overflow-wrap: anywhere }}
  footer {{ border-top: 1px solid #b0c9c2; padding-top: 1rem }}
  @page {{ size: A4 landscape; margin: 16mm }}
  @media print {{ body {{ padding: 0; background: #fff }} main {{ break-inside: avoid }} }}
</style>
</head>
<body>
<main>
  <p>Geo-Explorer</p>
  <h1>Certificado de conclusão</h1>
  <p class="nome">{campos['nome']}</p>
  <p>Concluiu a trilha de <strong>{campos['tecnologia']}</strong>.</p>
  <dl>
    <div><dt>Nível</dt><dd>{campos['nivel']}</dd></div>
    <div><dt>Carga horária</dt><dd>{campos['horas']} h</dd></div>
    <div><dt>Emissão (UTC)</dt><dd>{campos['data_emissao_utc']}</dd></div>
  </dl>
  <p>Código de emissão <code>{campos['codigo']}</code></p>
  <footer>{campos['aviso']}</footer>
</main>
</body>
</html>
"""
