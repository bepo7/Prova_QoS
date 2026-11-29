# Prova_QoS — COS482 Qualidade de Software (2026/2)

Site de estudo para a prova teórica de COS482 (UFRJ), com o resumo de cada aula, uma síntese do essencial e as listas de exercícios com as resoluções escondidas.

O conteúdo foi elaborado a partir dos slides e das listas de exercícios publicados no Moodle da disciplina. Os PDFs originais não fazem parte deste repositório.

## Estrutura

- `conteudo/`: os resumos e as resoluções em Markdown, um arquivo por aula, mais `essencial.md`.
- `docs/index.html`: o site gerado, publicado no GitHub Pages.
- `tools/build.py`: o gerador do site.
- `materiais/`: os PDFs originais, guardados **só localmente** (está no `.gitignore`).

## Regenerar o site depois de editar `conteudo/`

```bash
pip install markdown
python tools/build.py
```
