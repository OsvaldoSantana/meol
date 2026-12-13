# Documentação do MEOL

[← Visão geral](../README.md) · [Guia do leitor](guia-do-leitor.md) · [Glossário](glossario.md)

O sistema parte de uma pergunta prática: **como explicar cada número e cada decisão de um
aporte?** Este índice leva ao documento que responde à sua pergunta, mantendo as fontes
originais de regras, planejamento e evidências.

## Escolha seu caminho

| Quero… | Comece por | Depois consulte |
|---|---|---|
| Entender em poucos minutos | [Guia do leitor](guia-do-leitor.md) | [Sete doutrinas](doutrinas.md) |
| Usar a porta mensal | [Aporte do mês](uso/aporte-do-mes.md) | [Limites e dependências no plano](../PLANO.md) |
| Entender a arquitetura | [Levantamento aplicado](arquitetura/levantamento-aplicado-2026-10-16.md) | [Matriz de aderência](arquitetura/matriz-de-aderencia.md) |
| Auditar um resultado | [Trilha de 30 minutos](guia-do-leitor.md#30-minutos--auditar-um-número-de-ponta-a-ponta) | [Reprodução dos dados](reproduzir.md) |
| Conhecer decisões e alternativas | [Decisões](decisoes/) | [Onde o motor roda](decisoes/P-165-onde-o-motor-roda.md) |
| Entender o desenho da interface | [Mapa de telas](ux/mapa-de-telas-v1.md) | [Contrato de saída F0](ux/F0-contrato-de-saida.md) |
| Propor uma mudança | [CONTRIBUTING](../CONTRIBUTING.md) | [Protocolo do projeto](../CLAUDE.md) |

## Onde cada informação é mantida

| Informação | Fonte de referência | Como ler |
|---|---|---|
| Destino, ordem e marcos | [PLANO](../PLANO.md) | A ordem do plano prevalece sobre índices e resumos |
| Pendências ativas | [PENDENCIAS](../PENDENCIAS.md) | Dono, gatilho e classe indicam o próximo movimento |
| Contagem atual | [Estado gerado](estado.md) | Gerado automaticamente; não editar à mão |
| Regras e procedência | [Política](../alocacao/politica.yaml) e [custos](../alocacao/custos.yaml) | Dados lidos pelo motor, com limitações registradas |
| Achados e retratações | [ACHADOS](../ACHADOS.md) | Evidência e contexto histórico preservados |
| Dados e fontes | [Fontes](fontes/README.md) e [acervo](acervo/) | Origem, versões e termos de uso |
| Qualidade do processo | [Métricas](metricas/README.md) | Verifique o que cada medida cobre |

## Ler o estado sem confundir as etapas

**Legenda:** 🟢 Implementado/evidenciado · 🔵 Em andamento documentado · 🟡 Pendente/a definir · 🟣 Experimental · 🔴 Bloqueio/cuidado concreto. A cor sempre acompanha um texto; não indica, sozinha, qualidade ou aprovação.

Uma implementação pode existir sem ter concluído o uso real. Uma decisão proposta pode
estar bem documentada e ainda depender de aprovação. O [PLANO](../PLANO.md) explicita
essa diferença para M1, M2, M3 e M4; este índice não redefine seus critérios.

> [!TIP]
> Leia os documentos históricos como registro de uma época. Para decidir o próximo passo,
> volte ao plano e às pendências ativas.
