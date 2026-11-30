# Agrotec

O **Agrotec** é uma proposta de **robô de plantio automático** para reduzir a repetição de depositar sementes uma a uma. A ideia é que o robô se desloque pela área de cultivo com uma semeadora acoplada. Ao coordenar a liberação das sementes com o avanço, o projeto busca manter um espaçamento mais regular ao longo da linha de plantio.

Para quem opera o protótipo, a câmera e a telemetria ajudam a acompanhar o percurso, enquanto o painel e o app oferecem controle remoto. O robô aparece nos repositórios da equipe como **Projeto Éden**.

## Como o plantio deve funcionar

1. **Percorrer a linha de plantio.** A base móvel leva a semeadora pelo terreno. O reboque articulado liga o mecanismo de plantio ao robô.
2. **Depositar as sementes.** A semeadora é a parte que deve liberar as sementes no solo à medida que o robô avança. A meta é coordenar o deslocamento e a liberação para obter um espaçamento regular.
3. **Acompanhar a operação.** A câmera frontal e o sensor ultrassônico ajudam a observar o trajeto e medir distâncias. O painel Continuum-Eve mostra os dados recebidos do robô, e o app Ventol reúne a câmera e os controles remotos.

Os repositórios consultados documentam o monitoramento e a operação remota. A validação do ciclo completo de semeadura automática, incluindo a regularidade do espaçamento, ainda depende de teste com o protótipo físico.

## Modelo 3D do robô

As quatro vistas do material da equipe mostram como o robô se conecta à semeadora e onde ficam os principais componentes.

| Estrutura completa | Parte frontal |
| --- | --- |
| ![Vista lateral do robô com a semeadora acoplada](estrutura-completa.png) | ![Vista frontal com os encaixes do sensor ultrassônico e do ESP32-CAM](parte-frontal.png) |
| Robô e semeadora vistos de lado. | Região de montagem do sensor ultrassônico e da câmera ESP32-CAM. |

| Interior da semeadora | Reboque |
| --- | --- |
| ![Vista interna do conjunto circular da semeadora](semeadora.png) | ![Detalhe do braço de acoplamento e do ponto de articulação](reboque.png) |
| Detalhe de como as peças se distribuem ao redor do eixo. | Vista dos encaixes e da articulação entre o robô e a semeadora. |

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

As versões linkadas são as consultadas para os guias. A confirmação dos commits usados na apresentação da feira ainda está pendente. Para incluir esses materiais ou melhorar a documentação, siga o [guia de contribuição](../../../CONTRIBUTING.md).

[Voltar ao catálogo](../../../README.md)
