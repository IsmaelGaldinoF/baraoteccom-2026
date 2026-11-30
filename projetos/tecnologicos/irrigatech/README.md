# irrigatech

Projeto de acompanhamento de plantas e irrigação. O aplicativo reúne leituras de umidade e luminosidade, cadastro de plantas e uma demonstração visual dos modos de irrigação. O site apresenta o projeto e demonstra um painel de sensores no navegador.

## Componentes

| Componente | O que está disponível |
| --- | --- |
| [Aplicativo mobile](mobile/README.md) | Guia de execução, estrutura do código e roteiro de testes. [Código-fonte](https://github.com/Eli0708-bit/IrrigaTechApp) e [commit consultado](https://github.com/Eli0708-bit/IrrigaTechApp/tree/03b05563bff418c496a250e262ce21f4154fa5ed). |
| [Site](web/README.md) | Página de apresentação e painel demonstrativo com API simulada em Node.js e Express. [Código-fonte](https://github.com/brunosilvavieira1901/projeto-irrigacao-2026) e [commit consultado](https://github.com/brunosilvavieira1901/projeto-irrigacao-2026/tree/ae2a01cbc5c942d9414b65689bfe547b34e55a1c). |

## Como funciona

1. O app consulta no Supabase a última leitura com os valores de até três sensores e de luminosidade. Quando uma nova leitura entra na tabela monitorada, a Home refaz a consulta.
2. Ao cadastrar uma planta, o app grava uma zona e associa um sensor a ela. A primeira leitura criada pelo cadastro é um dado de exemplo.
3. Os controles de irrigação manual e automática simulam o acionamento na interface. Para integrar uma bomba, a próxima equipe precisará confirmar o protocolo e o caminho de envio dos comandos com os responsáveis pelo hardware.

4. O site consulta sua própria API Express, que gera valores simulados de umidade, temperatura e consumo de água. Na versão consultada, o painel web usa uma fonte de dados independente do Supabase do app.

## Começar e dar continuidade

Para abrir o painel demonstrativo no navegador, siga o [guia web](web/README.md). Abra o [guia mobile](mobile/README.md) para instalar as dependências e configurar um Supabase de desenvolvimento. A versão consultada usa cadastro e login locais no aparelho. Para evoluir o protótipo, registre com a equipe o esquema do banco, o fluxo de autenticação e o funcionamento do hardware.

Proponha mudanças de código no repositório de origem. Para complementar o acervo, siga o [guia de contribuição](../../../CONTRIBUTING.md). A confirmação do commit apresentado na feira e os materiais da apresentação ainda estão pendentes.

[Voltar ao catálogo](../../../README.md)
