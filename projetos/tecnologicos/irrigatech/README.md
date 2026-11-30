# irrigatech

O **irrigatech** automatiza a irrigação de um cultivo. O ESP8266 mede a umidade em três pontos do solo, calcula a média e aciona uma bomba de água quando o resultado fica abaixo de **35%**. Em vez de manter a bomba ligada, o firmware libera água em pulsos curtos e mede o solo de novo após cada pausa de absorção. Um sensor de luz complementa as leituras enviadas para monitoramento.

## Como funciona a irrigação automática

1. **Medir.** O ADS1115 converte os sinais dos três sensores de umidade e do sensor de luminosidade (LDR). O ESP8266 usa a calibração de cada sensor para calcular os percentuais de umidade e a média dos três pontos.
2. **Irrigar.** Abaixo de 35%, o ESP8266 pode acionar o relé da bomba por **1 segundo**. Em seguida, espera **10 segundos** para a água ser absorvida antes de uma nova medição. O ciclo para ao atingir o limite ou após **cinco pulsos**, com intervalo mínimo de **60 segundos** entre ciclos.
3. **Registrar.** Ao fim da avaliação, o ESP envia por Wi‑Fi as três leituras de umidade, a média, a luminosidade e o estado da bomba para um **servidor Python**. A luminosidade é registrada como indicador. A decisão de irrigar usa a umidade média.

## Diagrama do protótipo

![Diagrama do irrigatech com sensores de solo e luz, ADS1115, ESP8266, relé, bomba e alimentação](diagrama-irrigatech.png)

O diagrama ilustra o conjunto e o fluxo da irrigação. Para montar a bancada, confirme os terminais, a alimentação e os níveis elétricos dos módulos com a equipe. No firmware, o ADS1115 usa o endereço `0x48` e está no barramento I²C (`GPIO5/D1` para SCL e `GPIO4/D2` para SDA). Os canais A0 a A2 recebem os sensores de umidade, e A3 recebe o LDR. O relé está configurado em `GPIO14/D5`, com acionamento em nível alto.

## Componentes do projeto

| Componente | Função | Material |
| --- | --- | --- |
| **ESP8266 e bomba** | Faz a decisão de irrigar, aciona o relé e envia a telemetria. | [Firmware MicroPython](esp8266.py) |
| **Aplicativo mobile** | Consulta leituras de umidade e luz no Supabase e permite cadastrar plantas. Os controles na interface da versão consultada simulam o acionamento. | [Guia mobile](mobile/README.md) · [Repositório original](https://github.com/Eli0708-bit/IrrigaTechApp) · [commit consultado](https://github.com/Eli0708-bit/IrrigaTechApp/tree/03b05563bff418c496a250e262ce21f4154fa5ed) |
| **Site** | Apresenta o projeto e oferece um painel demonstrativo com uma API de dados simulados. | [Guia web](web/README.md) · [Repositório original](https://github.com/brunosilvavieira1901/projeto-irrigacao-2026) · [commit consultado](https://github.com/brunosilvavieira1901/projeto-irrigacao-2026/tree/ae2a01cbc5c942d9414b65689bfe547b34e55a1c) |

O acionamento da bomba acontece no ESP8266. Para comprovar o fluxo de dados até o app, falta identificar e testar o servidor Python que recebe as leituras e as encaminha ao Supabase. O site demonstrativo usa sua própria API Express.

## Como testar o firmware

1. Prepare o ESP8266 com MicroPython e confirme a disponibilidade de `urequests` no dispositivo.
2. Em uma cópia local de [`esp8266.py`](esp8266.py), preencha `SSID`, `SENHA` e `URL_SERVIDOR_PYTHON` com os valores do ambiente de teste. O arquivo público contém valores de exemplo.
3. Antes do primeiro teste, ajuste `MODO_TESTE = True` e mantenha a bomba desconectada. Envie a cópia para a placa, execute-a pelo console e verifique a identificação do ADS1115, as leituras e o retorno HTTP. Revise os valores de calibração para os sensores da bancada.
4. Com a montagem validada, teste em bancada o acionamento supervisionado e confirme que a bomba desliga ao fim de cada pulso. Use os [guias mobile](mobile/README.md) e [web](web/README.md) para testar as interfaces separadamente.

Para propor melhorias na documentação ou acrescentar os materiais da feira, siga o [guia de contribuição](../../../CONTRIBUTING.md).

[Voltar ao catálogo](../../../README.md)
