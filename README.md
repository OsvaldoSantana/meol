<div align="center">

# MEOL

**Um sistema de análise e aporte em que cada número diz de onde veio.**

Inspirado no método do [Bastter.com](https://bastter.com), sem vínculo com o site.
Adota a disciplina do método e diverge em pontos documentados, um a um, em
[O que o MEOL adota e onde diverge](docs/divergencias-do-metodo.md).

[![Testes](https://github.com/OsvaldoSantana/meol/actions/workflows/testes.yml/badge.svg)](https://github.com/OsvaldoSantana/meol/actions/workflows/testes.yml)
[![Captura CVM](https://github.com/OsvaldoSantana/meol/actions/workflows/captura_cvm.yml/badge.svg)](https://github.com/OsvaldoSantana/meol/actions/workflows/captura_cvm.yml)
![Estado: desenvolvimento](https://img.shields.io/badge/estado-em_desenvolvimento-0969DA)
![Python 3.11](https://img.shields.io/badge/python-3.11-3776AB?logo=python&logoColor=white)
[![Código: Apache-2.0](https://img.shields.io/badge/c%C3%B3digo-Apache--2.0-D22128)](LICENSE)
[![Prosa: CC BY 4.0](https://img.shields.io/badge/prosa-CC%20BY%204.0-EF9421)](LICENSE-DOCS)

[O que é](#o-que-é) · [As sete doutrinas](#as-sete-doutrinas) · [Como funciona](#como-funciona) · [Rodar](#rodar) · [Auditar um número](#auditar-um-número) · [Mapa](#mapa-do-repositório) · [Licença](#licença)

</div>

> **Abstract.** MEOL is a personal portfolio-allocation system for the Brazilian market in which
> every number carries its provenance: source, access date, status, and what it blocks. A
> calculation that depends on an unconfirmed input refuses to run instead of defaulting to zero.
> Rules live in versioned YAML, assets pass through named gates rather than a score, and
> hypotheses are pre-registered with hashes before any data is touched. Written in Portuguese.

> [!IMPORTANT]
> **Estado do produto:** há código de análise e aporte, mas o marco de primeiro uso real
> continua pendente no [PLANO](PLANO.md). Um teste aprovado não encerra esse marco.

**Legenda:** 🟢 Implementado/evidenciado · 🔵 Em andamento documentado · 🟡 Pendente/a definir · 🟣 Experimental · 🔴 Bloqueio/cuidado concreto. A cor sempre acompanha um texto; não indica, sozinha, qualidade ou aprovação.

**Para quem:** o mantenedor que pretende usá-lo na própria rotina; quem quer estudar a procedência
dos cálculos; e desenvolvedores que desejam reproduzir ou revisar a implementação.
O uso por terceiros depende das decisões registradas no [PLANO](PLANO.md).

**Visão:** chegar da origem do dado à decisão explicada de aporte, incluindo uma régua de
empresa quando os marcos M2 e M3 forem cumpridos. A ordem permanece a do plano existente.

**Explore por pergunta:** [entender os módulos](docs/README.md) ·
[entender os termos](docs/glossario.md) · [usar a porta mensal](docs/uso/aporte-do-mes.md) ·
[ver o que falta](PENDENCIAS.md).

**Arquitetura e requisitos:** [levantamento aplicado ao MEOL](docs/arquitetura/levantamento-aplicado-2026-10-16.md) e [matriz de aderência](docs/arquitetura/matriz-de-aderencia.md). A avaliação não altera a ordem do PLANO.

**Por onde começar:** o [guia do leitor](docs/guia-do-leitor.md) tem três caminhos — 5 minutos
para saber o que é, 30 para auditar um número de ponta a ponta, e o de quem quer contribuir.

---

## O que é

A cada aporte, o sistema diz **quanto** vai **para onde**, com **procedência em cada
número**: de onde ele veio, quem escolheu a regra, e o que aconteceria se a escolha fosse
outra.

O que ele **não** é:

- **Não é um otimizador.** DeMiguel, Garlappi & Uppal (2009) testaram 14 modelos de
  otimização de carteira, e nenhum bateu a divisão igual (1/N) fora da amostra. Aqui as
  regras são declaradas e testáveis, nunca um ótimo derivado.
- **Não é um backtest rodando atrás de um resultado.** As hipóteses são
  **pré-registradas**, com ordem de execução e orçamento de testes, antes de o dado ser
  tocado. O histórico público deste repositório é o verificador externo.
- **Não é recomendação de investimento.** É um sistema pessoal, publicado para ser lido,
  auditado e reaproveitado.

> **Idioma.** O projeto é escrito em português. Código e YAML ficam em ASCII, sem acento,
> por convenção; a prosa usa acentuação normal.

## As sete doutrinas

O projeto é governado por sete doutrinas: procedência por valor, regras como dados, portões em
vez de pontuação, pré-registro com impressão digital, limitações declaradas, nada sai do
universo por falta de régua, e rotina que não depende de alguém lembrar. Código que viola uma
delas está errado mesmo com os testes passando.

O texto, com os erros que deram origem a cada uma, está num lugar só:
**[`docs/doutrinas.md`](docs/doutrinas.md)**.

## Como funciona

```mermaid
flowchart TD
    subgraph APORTE["M1: motor implementado"]
        ESTADO["Estado do usuário e preços necessários"] --> MOTOR["Motor de aporte e portões"]
        REGRAS["YAML: custos, política e procedência"] --> MOTOR
        MOTOR --> SAIDA["Quanto, para onde e por quê"]
        MOTOR --> RECUSA["Insumo não confirmado: recusa explicada"]
    end
    subgraph DADOS["Frente de dados e pesquisa"]
        FONTES["B3, CVM e NEFIN"] --> ACERVO["Capturas, versões e acervo por hash"]
        ACERVO --> LEITORES["Leitores e instrumentos de análise"]
        LEITORES --> REGUA["Régua de empresa: construção em curso"]
    end
    REGUA -.->|"Integração pendente; depende dos marcos"| MOTOR
    classDef implementado fill:#dafbe1,stroke:#1a7f37,color:#1f2328
    classDef pendente fill:#fff8c5,stroke:#9a6700,color:#1f2328
    classDef cuidado fill:#ffebe9,stroke:#cf222e,color:#1f2328
    class MOTOR,SAIDA implementado
    class REGUA pendente
    class RECUSA cuidado
```

O motor de aporte recebe o estado e as regras; a régua de empresa ainda depende dos
marcos seguintes. A seta pontilhada representa essa integração pendente. A existência
das capturas no código não substitui conferir a [execução atual no GitHub Actions](https://github.com/OsvaldoSantana/meol/actions).
As limitações de cada dado continuam registradas na política e nos laudos.

Os portões têm duas fases, porque decidem coisas diferentes. A fase **aporte** decide
*quanto* dinheiro segue (dívida, reserva) e pode encerrar o processo. A fase **universo**
decide *quais* rotas seguem (coerência, custo, tese, compromisso, dominância) e nunca
encerra. A ordem é dado em `alocacao/politica.yaml`, e o motor a itera.

### Onde o projeto está

| Marco | Resultado pretendido | Estado registrado e evidência |
|---|---|---|
| **M1 · decidir o aporte** | Explicar valor, classe, rota, custo e imposto | 🟡 Código e porta de uso prontos; **uso real ainda pendente**, conforme [PLANO §2](PLANO.md#2-marcos-com-o-estado-medido) |
| **M2 · decidir com dado próprio** | Ler balanços e eventos do próprio acervo | 🔵 Em andamento; leitor da CVM implementado, com lacunas e dependências no [caminho crítico](PLANO.md#3-caminho-crítico--o-motor-decisão-de-0310) |
| **M3 · decidir o papel** | Aplicar régua de empresa pré-registrada e medida | 🔴 Depende de M2; não declarar seleção de papéis concluída |
| **M4 · automatizar as capturas** | Capturar e sinalizar falhas | 🟢 Automação implementada; histórico no [PLANO](PLANO.md), execução vigente em [Actions](https://github.com/OsvaldoSantana/meol/actions) |

Esta tabela resume o plano existente; não cria novos marcos, prazos ou aceites.

O plano, com a ordem do que falta e o motivo da ordem, está em [`PLANO.md`](PLANO.md).
O que está aberto, com dono, gatilho e classe, está em [`PENDENCIAS.md`](PENDENCIAS.md).

## Rodar

Requer **Python 3.11**. A faixa é fechada de propósito: um resultado pré-registrado só se
reproduz no ambiente que o produziu.

```bash
git clone https://github.com/OsvaldoSantana/meol.git
cd meol
python -m pip install ".[dev,lint,paralelo]"
```

As versões ficam pinadas com `==` num lugar só, o [`pyproject.toml`](pyproject.toml). Para
conferir o ambiente antes de acreditar num número:

```bash
python alocacao/ambiente.py          # diz se o instalado bate com o declarado
python alocacao/demo_aporte.py       # demonstração do motor de aporte
python alocacao/cenarios.py          # varredura de cenários
python alocacao/impacto.py <alvo>     # o que alcança uma constante, função ou campo
```

Na raiz do repositório, o comando central executa as cinco suítes, lint e tipos,
com o mesmo recorte sem dados privados usado no CI:

```bash
python tools/testar.py
```

O resultado vale para o ambiente em que foi executado. Para conhecer o alcance dos testes,
consulte [CONTRIBUTING.md](CONTRIBUTING.md).

**O que um clone sozinho não roda.** Os testes marcados `slow` leem o acervo de dados de
mercado, com gigabytes do COTAHIST e dos arquivos da CVM. Ele fica num armazém privado e não
vai para o git. Os marcados `acervo` leem os fatores do NEFIN, que também moram só no armazém:
os termos do NEFIN não autorizam redistribuir o arquivo ([nota da fonte](docs/fontes/nefin.md)).
Os marcados `privado` leem a situação financeira real, que também fica fora por desenho. O
comando acima exclui os três pelo marcador. Quem rodar os `slow` sem o acervo
vê pulados os que dependem dele, e `pytest -rs` diz o motivo de cada um.

## Auditar um número

O projeto foi feito para ser conferido, não acreditado. Os caminhos:

- **Uma constante:** abra `alocacao/custos.yaml`. Cada valor traz `status`, `fonte`,
  `acesso`, e `expira` quando envelhece. `python alocacao/impacto.py <nome>` mostra o que
  depende dela.
- **Um pré-registro:** os de [`docs/aprendizado/`](docs/aprendizado/) valem a partir do
  commit em que foram publicados, e o sha256 de cada versão fica registrado nas emendas e no
  `PENDENCIAS.md`. Para conferir: `git show <commit>:<arquivo> | sha256sum`.
- **Um dado de mercado:** todo arquivo capturado tem hash em
  [`docs/acervo/`](docs/acervo/), e o registro de cada observação, inclusive quando nada
  mudou, é commitado pelo robô da captura.
- **Um achado:** [`ACHADOS.md`](ACHADOS.md) traz a medição que o prova e o teste que impede
  a volta. Achado derrubado não some: fica como retratação, com a causa do erro.
- **O processo:** [`docs/metricas/`](docs/metricas/) registra os erros do próprio processo:
  quem achou, qual régua da casa pegaria, e os commits que introduziram e corrigiram cada um.

## Mapa do repositório

```
alocacao/        o motor: custos, política, portões, teses, aporte, fatores
fase0/           o dado: captura, armazém, leitura do COTAHIST e da CVM, ajuste por proventos
auditoria/       os instrumentos que auditam o próprio projeto
tools/           análise das sessões de trabalho
docs/
  doutrinas.md   as sete doutrinas, fonte única
  guia-do-leitor.md  três caminhos: 5 min, 30 min, contribuidor
  reproduzir.md  capturar da fonte e conferir os sha256, sem o armazém
  auditoria/     os laudos: escopo, definições, medições
  aprendizado/   pré-registros da família de aprendizado de máquina
  acervo/        registro e hash de cada captura
  fontes/        uma nota por fonte primária, com o trecho conferido
  schemas/       leiautes de arquivo como dado (P2)
  decisoes/      decisões com alternativas e riscos
  metricas/      métricas do processo
  referencia/    laudos e desenhos
  historico/     registros vencidos, mantidos como história
CLAUDE.md        doutrina, método e história; lido em toda sessão de trabalho
PLANO.md         destino e ordem
PENDENCIAS.md    o que está aberto
ACHADOS.md       o que foi achado, e como
```

## Contribuir

Issues e pull requests são bem-vindos. Instalação, testes, as três regras da casa e a convenção
de commit estão em [`CONTRIBUTING.md`](CONTRIBUTING.md). Vulnerabilidade, inclusive dado pessoal
exposto, vai por relato privado: [`SECURITY.md`](SECURITY.md). Para citar o projeto:
[`CITATION.cff`](CITATION.cff). Para conferir o dado de mercado sem o nosso armazém:
[`docs/reproduzir.md`](docs/reproduzir.md).

## Licença

- **Código** (`.py`, `.yaml`, `.toml`, workflows): [Apache License 2.0](LICENSE).
- **Prosa** (`.md`: doutrina, achados, laudos, pré-registros): [CC BY 4.0](LICENSE-DOCS).
  Atribuição: *Osvaldo Santana da Silva Junior, projeto MEOL*.
- **Dados de terceiros** (fatores do NEFIN, trechos citados de fontes externas) continuam
  sendo dos seus autores. O [`NOTICE`](NOTICE) diz o que cada licença cobre e o que fica de fora.

O MEOL não tem vínculo com o Bastter.com nem com seus autores.
