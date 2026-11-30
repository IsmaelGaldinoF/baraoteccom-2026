# ZEWA

O **ZEWA** é um projeto de prevenção de incêndios por monitoramento ambiental. O **EcoGuard** é o painel do projeto, desenvolvido para celular e navegador. Ele reúne medições de temperatura, umidade do ar e sinais do sensor de fumaça ou gases para ajudar quem acompanha um local a identificar alterações e consultar o histórico por zona.

## Para que serve

Uma leitura isolada descreve um momento. Ao organizar as medições por local e horário, o painel ajuda a equipe a perceber uma mudança, conferir de onde ela veio e decidir onde verificar a situação. O conjunto tem função de protótipo de monitoramento e demonstração.

## Como os dados chegam ao painel

1. Sensores medem umidade, temperatura e sinais de fumaça ou gases. Na montagem proposta abaixo, o ESP8266 reúne as medições e usa Wi-Fi para enviar os dados.
2. O servidor Python do EcoGuard recebe o JSON em `POST /dados` e registra as leituras no Supabase. A implementação consultada espera valores para duas zonas.
3. No celular ou navegador, a interface consulta as leituras e reúne indicadores, gráficos e histórico. O guia mostra como executar as duas versões a partir do mesmo repositório.

## Diagrama do ESP8266

![Diagrama de bancada do EcoGuard com sensores de umidade, temperatura e fumaça conectados ao ESP8266 e fluxo de dados até o painel](imagens/diagrama-esp8266-ecoguard.png)

A imagem é uma **proposta de bancada**. Ela usa um DHT22 como exemplo de módulo que mede temperatura e umidade do ar na mesma linha digital e um MQ-2 como exemplo de sensor de fumaça e gases. Para a opção analógica, confirme o limite da entrada ADC da placa e use a adaptação de tensão apropriada ao módulo. Os modelos, a alimentação, os pinos e o firmware do ESP usados pela equipe ainda precisam ser confirmados. [Guia do ESP8266](https://docs.espressif.com/projects/esp-techpedia/en/latest/esp-friends/get-started/try-firmware/try-firmware-hardware/esp8266.html) · [Manual do DHT22/AM2302](https://www.aosong.com/uploadfiles/2025/04/20250417105409216.pdf) · [Ficha técnica do MQ-2](https://www.winsen-sensor.com/d/files/semiconductor/mq-2.pdf).

## Código e execução

- [Guia do EcoGuard para celular e navegador](ecoguard/README.md)
- [Repositório original](https://github.com/Well-jr-011/EcoGuard) e [commit consultado](https://github.com/Well-jr-011/EcoGuard/tree/6aecf7cc95eaa73769e0266ed9d4c926a34a858e)

O acervo já reúne a documentação do aplicativo, do servidor e da proposta de bancada. Para completar o registro, resta validar o diagrama com a equipe e registrar a versão do firmware e da montagem apresentada na feira.

[Voltar ao catálogo](../../../README.md)
