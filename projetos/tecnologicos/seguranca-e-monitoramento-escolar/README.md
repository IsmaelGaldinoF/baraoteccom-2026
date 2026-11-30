# Segurança e Monitoramento Escolar

O **Segurança e Monitoramento Escolar** ajuda a equipe da escola a saber **onde ocorreu uma leitura e o que o sensor registrou**. Em um espaço com várias áreas, essa informação ajuda a decidir onde verificar uma ocorrência e a consultar o histórico depois.

O protótipo reúne um sensor PIR para movimento e um MQ-2 para leituras associadas à presença de gases ou fumaça. O painel web mostra os sensores e o histórico, e o app SchoolSafe permite consultar no celular a localização e o estado dos dispositivos. Os registros servem de apoio à avaliação pela equipe responsável.

## Diagramas dos sensores

Estas imagens ilustram os ensaios de bancada com Arduino Uno. O [guia de sensores e firmware](sensores/README.md) reúne os exemplos de bancada e descreve também a versão com ESP8266.

### Sensor de movimento PIR

O circuito mostra o sensor de movimento ligado ao Arduino Uno e um LED que pode indicar uma detecção durante o teste.

![Diagrama de bancada com Arduino Uno, sensor de movimento PIR e LED](imagens/sensor-pir.png)

### Sensor de gases e fumaça MQ-2

O circuito mostra o módulo MQ-2 ligado ao Arduino Uno, com LEDs vermelho e verde para indicação visual e um buzzer para sinalização sonora.

![Diagrama de bancada com Arduino Uno, módulo MQ-2, dois LEDs e buzzer](imagens/sensor-mq2.png)

## Componentes

| Componente | Função | Código-fonte |
| --- | --- | --- |
| [Painel web](web/README.md) | Consulta sensores, leituras e eventos e oferece o chat opcional da UmbrellA. | [Repositório](https://github.com/joao555145/SEGURANCA-E-MONITORAMENTO-ESCOLAR) · [commit consultado](https://github.com/joao555145/SEGURANCA-E-MONITORAMENTO-ESCOLAR/tree/c0f40da2d7070a5b4db55787135b6caf17e9c235) |
| [App SchoolSafe](mobile/README.md) | Mostra mapa, estado dos detectores e histórico no celular. | [Repositório](https://github.com/Rafael11100/SchoolSafe-App) · [commit consultado](https://github.com/Rafael11100/SchoolSafe-App/tree/5aabb21d01a1855131242571ecb5742f1ba94878) |
| [Sensores e firmware](sensores/README.md) | Exemplos de bancada com PIR, MQ-2, ADS1015, ESP8266 e Arduino. | [Repositório](https://github.com/joao555145/CODIGO-DOS-SENSORES) · [commit consultado](https://github.com/joao555145/CODIGO-DOS-SENSORES/tree/7690e3f7ecc0f5b1005d5803e4620556c1516f25) |

## Como as partes se conectam

1. Em bancada, o ESP8266 lê a saída de movimento do PIR e recebe a leitura analógica do MQ-2 pelo ADS1015.
2. No fluxo previsto, o JazzSecurity recebe a telemetria, mantém o cadastro dos sensores e autentica o acesso administrativo. O [contrato da API](https://github.com/joao555145/SEGURANCA-E-MONITORAMENTO-ESCOLAR/blob/c0f40da2d7070a5b4db55787135b6caf17e9c235/docs/API-CONTRACT.md) descreve o formato esperado de envio e de consulta.
3. A web e o app consultam o mesmo backend. Um depende da API para carregar o painel no navegador e o outro usa os dados para atualizar o mapa, os cartões e o histórico no celular.
4. A web usa o Adan-Stella exclusivamente para o chat opcional da UmbrellA. A conversa tem uma integração própria, independente da coleta de sensores.

## Como rodar e dar continuidade

Comece pelos guias [web](web/README.md) e [mobile](mobile/README.md). Para validar o fluxo com dados de teste, obtenha da equipe o endereço do JazzSecurity, uma conta autorizada e a configuração de desenvolvimento. Para a placa, siga o [roteiro de bancada](sensores/README.md) e confirme se há um firmware compatível com o contrato atual. O exemplo de envio consultado usa um formato anterior ao exigido pelo backend documentado.

Os commits acima são as versões consultadas para os guias. A confirmação das versões apresentadas na feira e dos materiais da apresentação fica pendente. Proponha correções de código nos repositórios de origem e use o [guia de contribuição do acervo](../../../CONTRIBUTING.md) para complementar esta documentação.

[Voltar ao catálogo](../../../README.md)
