# asvistudio.github.io

Site da Asvi Studio no GitHub Pages: página do estúdio, do Foco360, política de privacidade,
termos de uso, suporte e `app-ads.txt` (AdMob) na raiz. Português e inglês.

| Página | Endereço |
| --- | --- |
| Política de privacidade (link da Play Console) | https://asvistudio.github.io/foco360/privacidade/ |
| Privacy policy (English) | https://asvistudio.github.io/en/foco360/privacy/ |
| Termos de uso | https://asvistudio.github.io/foco360/termos/ |
| Suporte | https://asvistudio.github.io/suporte/ |
| app-ads.txt | https://asvistudio.github.io/app-ads.txt |

## Como editar

Os HTML saem de `_fonte/build.py` (textos em pt e en no mesmo arquivo). Depois de mudar:

```
python3 _fonte/build.py . asvistudio.apps@gmail.com
```

Sem build no servidor (`.nojekyll`). O estilo fica em `assets/style.css`; as fontes Unbounded e
Manrope (SIL Open Font License) estão em `assets/`, sem chamar o Google Fonts.

A política de privacidade descreve o que o código do Foco360 faz (repositório `victor-full/foco360`).
Se o app passar a coletar algo novo, atualize a política e a data antes de enviar a versão à Play.
