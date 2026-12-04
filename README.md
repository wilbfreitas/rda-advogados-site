# Site RDA Advogados

Site estático (HTML, CSS e JS puros), sem etapa de build.

- `/` site e blog (`index.html`, imagens em `img/`)
- `/linktree/` Linktree da bio do Instagram (`linktree/index.html`)
- Configuração do site: bloco `CONFIG` no topo do script de `index.html` (e-mail, telefone, WhatsApp, redes, endereço, fotos, GTM)
- Publicação: GitHub Pages (branch `main`, pasta raiz). DNS no HostGator.

Para trocar uma foto: substituir o arquivo em `img/` mantendo o nome, ou apontar o novo nome em `CONFIG.fotos`.

## Como atualizar

O arquivo editável é `src/index.html`. As páginas de cada endereço (`/`, `/blog/`, `/blog/<artigo>/`, `/areas/<area>/`, `/sobre/`, `/diferenciais/`) são geradas a partir dele:

```
pip install playwright && playwright install chromium
python3 tools/prerender.py
```

Depois, envie as mudanças ao GitHub (branch `main`); o GitHub Pages publica sozinho.
