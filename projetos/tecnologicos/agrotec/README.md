# Agrotec

Projeto de robótica aplicada ao campo. No software da equipe, o protótipo aparece como **robô do Projeto Éden**. O painel web acompanha o estado do robô, e o aplicativo Ventol reúne a câmera, os indicadores e os controles de operação.

## Componentes

| Componente | Função | Código-fonte |
| --- | --- | --- |
| [Continuum-Eve](web/README.md) | Painel web em Angular com telemetria, tela de controle e a assistente UmbrellA. | [Repositório](https://github.com/User82bit/Continuum-Eve) · [commit consultado](https://github.com/User82bit/Continuum-Eve/tree/5a67ccf9a102ef5c6e9248e8d2a8680a30756f8e) |
| [Ventol](mobile/README.md) | Aplicativo Android em React Native e Expo com câmera, joystick, indicadores e controles. | [Repositório](https://github.com/User82bit/Ventol) · [commit consultado](https://github.com/User82bit/Ventol/tree/52427d45e32c48774f0b4f3df8533e058db4371f) |

## Como as partes se conectam

O **Adan-Stella** autentica o operador e intermedeia a comunicação com o robô. A telemetria chega às interfaces por SignalR. Na web, o painel pode exibir bateria, distância ultrassônica e contagem de plantas quando esses dados estão disponíveis. O Ventol recebe o estado do robô e usa o backend para encaminhar os comandos. A câmera do app usa um endereço de vídeo configurável.

A **UmbrellA** usa um resumo da telemetria para conversar sobre o estado do robô. A operação do robô acontece nas telas de controle e depende de uma conta administradora.

## Como rodar e dar continuidade

1. Siga o [guia web](web/README.md) ou o [guia mobile](mobile/README.md) para instalar as dependências e preparar um ambiente de desenvolvimento.
2. Combine com a equipe uma instância de testes do Adan-Stella, uma conta de operador e, para o app, um stream de câmera de bancada.
3. Confira a conexão e os indicadores antes de testar controle com o equipamento. Faça o teste do protótipo com a equipe responsável.

As versões linkadas são as consultadas para os guias. A confirmação dos commits apresentados na feira e as fotos da demonstração ainda estão pendentes no acervo. Para incluir esses materiais ou melhorar a documentação, siga o [guia de contribuição](../../../CONTRIBUTING.md).

[Voltar ao catálogo](../../../README.md)
