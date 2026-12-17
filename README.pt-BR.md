![demo](assets/demo.gif)

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

# ![logo](assets/logo.svg) ARA 1314 · Ateliê de Museus

> Uma bancada educativa que transforma a visita ao museu em projetos mão na massa ajustados ao público, ao tempo e aos materiais.

Interface em inglês (padrão), português e espanhol — use o seletor EN/PT/ES; a preferência fica salva no localStorage.

## O que faz

O Ateliê de Museus ("cria projetos inspirados em museus") pontua seis projetos de oficina inspirados em museus conforme público, minutos disponíveis, tamanho do grupo, materiais à mão e temas — e monta passos cronometrados, materiais faltantes, facilitadores e quantidades por participante.

- Seis modelos de projeto (mosaico, teatro de sombras, detetives de objetos, galeria em miniatura, mapa sonoro, estandarte têxtil)
- Pontuação transparente: temas, cobertura de materiais, tempo e público
- Plano de passos cronometrado nos seus minutos, facilitadores a cada 12 participantes
- Interface bancada trilíngue (EN padrão / PT / ES), escura premium, laranja queimado

## Demo determinística (offline, dados fictícios, data de referência 2026-12-17)

```bash
./bin/ara1314 demo
```

```text
ARA 1314 — Museum Atelier (demo, 2026-12-17)
audience teens · 90 minutes · group 24 · facilitators 2
- mosaic-tile        score  87 difficulty 2 missing [none] steps observe 14m > design 18m > make 45m > present 13m
- miniature-gallery  score  84 difficulty 3 missing [none] steps observe 14m > design 22m > build 40m > curate 14m
- object-detectives  score  76 difficulty 1 missing [pencil] steps observe 27m > sketch 27m > hypothesize 22m > present 14m
- textile-banner     score  73 difficulty 2 missing [none] steps observe 14m > design 18m > make 45m > present 13m
- sound-map          score  72 difficulty 1 missing [pencil] steps listen 31m > map 36m > present 23m
- shadow-theatre     score  66 difficulty 2 missing [lamp] steps story 18m > design 18m > build 31m > perform 23m
best mosaic-tile · ready 3/6
```

## Interface

![print](assets/print.png)

## Gráfico gerado pelo próprio código

![grafico](assets/grafico.svg)

## Como rodar

```bash
./bin/ara1314 demo
./bin/ara1314 plan exemplo/projeto.json
./bin/ara1314 grafico assets/grafico.svg
./bin/ara1314 serve
./bin/ara1314 --version
```

Depois abra http://127.0.0.1:13140 — só local, sem rede externa, sem telemetria, zero dependências (só biblioteca padrão).

## API local

- `GET /api/health` → `{"ok":true,"agente":"ara1314","porta":13140}`
- `GET /api/demo` → o plano da demo determinística em JSON
- `POST /api/plan` → planeja a partir do seu briefing `{audience, minutes, group_size, materials, themes}`

## Testes

```bash
python3 -m unittest discover -s tests -v
make check
```

Pontuação, escala de tempo, validação, API HTTP e os três dicionários i18n (mesmas chaves) e os três READMEs linkados.

## Privacidade

Tudo roda na sua máquina. Nenhum dado sai dela; sem contas, rastreadores ou chamadas externas. Seus arquivos só são lidos quando você os passa na linha de comando ou cola na página.

## Limites honestos

Apoio local de planejamento com modelos genéricos: adapte as atividades ao acervo, ao espaço, às regras de segurança e à acessibilidade do seu museu, supervisionando ferramentas e materiais conforme a faixa etária. Não substitui educadores nem equipes de mediação.

## Licença

MIT © 2026 allyxzs — see [LICENSE](LICENSE).
