# irrigatech

Projeto de acompanhamento de plantas e irrigação. O aplicativo reúne leituras de umidade e luminosidade, cadastro de plantas e uma demonstração visual dos modos de irrigação. A equipe também desenvolveu um site, cujo endereço ainda está pendente no acervo.

## Componentes

| Componente | O que está disponível |
| --- | --- |
| [Aplicativo mobile](mobile/README.md) | Guia de execução, estrutura do código e roteiro de testes. [Código-fonte](https://github.com/Eli0708-bit/IrrigaTechApp) e [commit consultado](https://github.com/Eli0708-bit/IrrigaTechApp/tree/03b05563bff418c496a250e262ce21f4154fa5ed). |
| Site | Link e instruções a receber da equipe. |

## Como funciona

1. O app consulta no Supabase a última leitura com os valores de até três sensores e de luminosidade. Quando uma nova leitura entra na tabela monitorada, a Home refaz a consulta.
2. Ao cadastrar uma planta, o app grava uma zona e associa um sensor a ela. A primeira leitura criada pelo cadastro é um dado de exemplo.
3. Os controles de irrigação manual e automática simulam o acionamento na interface. Para integrar uma bomba, a próxima equipe precisará confirmar o protocolo e o caminho de envio dos comandos com os responsáveis pelo hardware.

## Começar e dar continuidade

Abra o [guia mobile](mobile/README.md) para instalar as dependências e configurar um Supabase de desenvolvimento. A versão consultada usa cadastro e login locais no aparelho. Para evoluir o protótipo, registre com a equipe o esquema do banco, o fluxo de autenticação e o funcionamento do hardware.

Proponha mudanças de código no repositório de origem. Para complementar o acervo, siga o [guia de contribuição](../../../CONTRIBUTING.md). A confirmação do commit apresentado na feira e os materiais da apresentação ainda estão pendentes.

[Voltar ao catálogo](../../../README.md)
