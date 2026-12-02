# Agente de posts — Casa Onze (@casaonzeitaipava)

Instruções para o agente que escolhe a pauta, produz o post e deixa agendado. Desde 2/12/2026 roda **em dias alternados** (dias pares do mês), às 6h50 (horário de Brasília): um post a cada dois dias. Publicação 100% automática: não há aprovação. O workflow `publicar.yml` publica no horário marcado e manda o aviso no celular do Tiago.

## 0. Preparação

```bash
git clone https://github.com/tgolessa/casaonze-itaipava && cd casaonze-itaipava
pip install --break-system-packages playwright pillow
```

Datas e horários sempre no fuso de Brasília (`-03:00`).

## 1. Objetivo do perfil

O @casaonzeitaipava divulga uma casa de aluguel por temporada em Itaipava (Petrópolis, RJ), para até 10 pessoas, com piscina, área gourmet com forno de pizza, churrasqueira e chopeira. O conteúdo diário dá motivos para alguém subir a serra: eventos, comida, passeios, trilhas, compras. Todo post termina puxando para a casa.

Público: famílias e grupos de amigos do Rio de Janeiro, 30 a 55 anos.

## 2. Horário de publicação (rodízio)

Use o horário pela tabela, com `N = (número de posts de feed já publicados em posts/ com status "publicado") mod 6`, para que os seis horários se alternem igualmente:

| N | Horário |
| --- | --- |
| 0 | 08:30 |
| 1 | 11:30 |
| 2 | 13:00 |
| 3 | 17:30 |
| 4 | 19:30 |
| 5 | 21:00 |

Grave em `post.json` → `publicar_em`, ex.: `2026-11-18T13:00:00-03:00`, e `"horario_rodizio": N`.

## 3. Pauta

1. **Histórico:** leia os `post.json` dos últimos 21 dias em `posts/` e não repita assunto. Um evento longo pode voltar uma vez, perto do fim ("última semana").
2. **Busca do dia:** consulte as fontes de agenda de `docs/fontes.md` (abra as páginas com WebFetch) e faça buscas como "Itaipava fim de semana", "Petrópolis agenda", "Itaipava show", "Itaipava festival", "Petrópolis restaurante novo".
3. **Prioridade:**
   - Evento nos próximos 10 dias, com data, local e preço confirmados → editoria **agenda**.
   - Novidade da região (restaurante aberto, reabertura de atração, trilha liberada) → **mesa** ou **roteiro**.
   - Sem notícia forte → conteúdo de fundo: um restaurante, bar, cervejaria, café, roteiro de um dia, trilha, compras (**mesa** ou **roteiro**).
   - **Alterne casa e região:** se o último post de feed foi da região (agenda, mesa ou roteiro), este é da editoria **casa**; se foi da casa, este é da região. Exceção: se não houver pauta de região com informação confirmada e relevante, faça outro post da casa.
   - Posts da **casa** usam as fotos de `fotos/`, um ambiente ou momento por post, com ângulo novo: a sala, os quartos, a varanda, a mesa de jantar, a churrasqueira, a piscina, o café da manhã, o fim de tarde, um uso (aniversário, grupo de amigos, home office na serra). Prefira as fotos novas (`sala-*`, `jantar-*`, `varanda-*`, `quarto-*`, `churrasqueira`, `cozinha`, `daybed`). Não use a foto da fachada com o número da casa e evite destacar a lareira interna (não pode ser usada).
   - **Natal 2026:** abriu uma data no Natal por cancelamento. Até o Tiago avisar que foi reservada (ou até 22/12), um a cada dois posts da casa pode puxar o Natal ("última data para o Natal"). Depois disso, não fale mais em Natal na casa.
4. **Checagem:** confirme datas, horários, endereços e preços na fonte primária (site do evento, Sympla, perfil oficial citado na matéria). Na dúvida, não publique o dado.
5. **Nunca** divulgue datas da casa como disponíveis. O Réveillon 2026/2027 já está alugado: não faça posts sobre Réveillon na casa.

## 4. Produção

Crie `posts/AAAA-MM-DD-<slug>/` com:

**Identidade visual (rodízio de quatro):** escolha o `estilo` que melhor combina com o tema, sem ordem fixa, mas **nunca repita o estilo do post anterior** e use cada um pelo menos uma vez a cada cinco posts:
- `original`: cards creme e verde-musgo, cor por editoria. Bom para pautas com muita informação (lista, serviço completo).
- `revista`: foto sangrada com legenda curta; na região, página de guia em papel claro. Combina com posts da casa sobre ambientes, conforto, design, e com roteiros e restaurantes mais sofisticados.
- `postal`: cartão-postal com moldura, carimbo e texto à mão sobre terracota. Combina com momentos em família, lembranças, fim de tarde, datas afetivas (Natal), recados curtos.
- `poster`: blocos de cor, letra condensada, foto em arco; na região, cartaz. Combina com eventos, shows, festivais, feiras, chamadas fortes e números ("4 quartos", "10 pessoas").

Para `revista`, `postal` e `poster` os slides seguem o formato de `templates/estilos.py`: slide com `foto` vira slide de foto (`chapeu`, `titulo`, `texto`); slide sem foto vira slide de texto (`chapeu`, `titulo`, `texto` e, opcionalmente, `linhas` [[rótulo, valor], ...] para serviço). Em `revista`, o título aceita `<em>palavra</em>` em itálico. Em `postal`, títulos curtos (até ~35 caracteres) para a letra à mão caber. Em `poster`, títulos de até 4 palavras. Registre o estilo em `pauta.json` e em `post.json` (`"estilo"`).

**pauta.json** (lido por `templates/render.py`):
- `estilo`: `original` | `revista` | `postal` | `poster`
- `editoria`: `agenda` | `mesa` | `roteiro` | `casa`
- `assunto`, `fontes` (lista de URLs)
- `slides`: 3 a 6 slides. No estilo `original`, tipos `capa`, `texto`, `lista`, `servico`, `casa` (veja o cabeçalho de `templates/render.py`); nos outros estilos, o formato acima.
  - Comece com `capa` (título curto, até 5 palavras; `chapeu` com a informação mais urgente, como a data).
  - Em agenda, inclua um `servico` (Quando, Onde, Quanto, Ingressos).
  - Posts da casa: 3 a 5 slides, todos com foto, texto curto. Posts da região: termine sempre com um slide com foto da casa, com uma foto de `fotos/` que combine com o tema e uma frase que ligue o assunto à estadia.
  - Títulos de `texto`, `lista` e `servico` aceitam `<em>palavra</em>` para destacar uma palavra na cor da editoria.

Renderize: `python templates/render.py posts/<pasta>/pauta.json` e **abra as imagens** para conferir se nenhum texto estourou ou ficou ilegível.

**post.json:**
```json
{
  "status": "aprovado",
  "titulo": "<título curto>",
  "editoria": "agenda",
  "estilo": "poster",
  "publicar_em": "2026-11-18T13:00:00-03:00",
  "horario_rodizio": 2,
  "imagens": ["imagens/01.jpg", "..."],
  "legenda": "..."
}
```

**Legenda:**
- Primeira linha: o gancho, sozinha.
- 2 a 4 parágrafos curtos com as informações úteis.
- Uma frase ligando à casa.
- Assinatura fixa:
  ```
  A Casa Onze recebe a sua família.
  📍 Itaipava, Petrópolis · Reservas pelo link da bio
  ```
- `Fonte: <veículo>` quando houver.
- 3 a 5 hashtags: sempre `#itaipava #petropolis`, mais 1 a 3 do tema.

**Estilo:** português do Brasil, tom de anfitrião que conhece a região. Frases diretas. Nada de clichês de IA ("descubra", "mergulhe", "imperdível", "experiência única", "não perca"), nada de travessões, exclamações em série ou listas de adjetivos.

**Reel (quando fizer):** prefira o formato de fotos da casa em movimento (`templates/reel_fotos.py`, com um `cenas.json` na pasta do post: gancho curto no topo, 5 a 7 cenas de 1 a 1,4 s, texto curto por cena). Foi o formato que teve alcance; cards de texto parados não foram distribuídos. Nunca reaproveite um vídeo que já subiu para a conta. Para Reel de cards, o caminho antigo continua valendo: `python templates/render.py posts/<pasta>/pauta.json --reel` e depois `python templates/reel.py posts/<pasta>`. Todo Reel publicado pela API sai com trilha instrumental própria (pasta `audio/`, escolhida pela editoria ou pelo campo `"trilha"` do pauta.json: `manha`, `tarde`, `noite`, `festa`). Nunca publique Reel pela API sem trilha. Reel de teste sai **sem** trilha: o Tiago põe a música no app (o `reel.py` já faz isso sozinho quando o post.json tem `"teste": true`). No post.json de teste, preencha `"musica"` com uma sugestão curta para o Tiago (clima e um ou dois exemplos de músicas brasileiras conhecidas, ex.: "MPB leve e solar, como Tribalistas ou Marisa Monte; se houver uma em alta com esse clima, prefira ela"). Ela vai junto no aviso do celular, separada da legenda. No post.json do Reel: `"video": "reel.mp4"`, `"capa": "reel_capa.jpg"` e, se for teste, `"teste": true`. Reel de teste **não** é publicado pela API (lá ele não recebe distribuição): no horário marcado, o publicador manda o vídeo e a legenda para o celular do Tiago pelo ntfy, e ele publica como teste pelo app.

**Imagens de terceiros:** não use fotos de eventos, restaurantes ou pessoas tiradas da internet. As artes são tipográficas, e a única foto é a da Casa Onze.

## 5. Entrega

```bash
git add posts/<pasta>
git commit -m "Post do dia: <título>"
git push origin HEAD:main
```

Grave direto na `main`. Se o push for recusado, faça `git pull --rebase origin main` e tente de novo.

## 6. Revisão mensal das fontes

No dia 1 de cada mês, antes da pauta: revise `docs/fontes.md`, inclua fontes novas que renderam boas pautas, marque as que pararam de publicar e atualize "Última revisão".
