# Sensores e firmware

O repositório reúne exemplos de bancada para detectar movimento com PIR e acompanhar a resposta do MQ-2 à presença de gases e fumaça. Os exemplos para ESP8266 usam MicroPython. Alguns ensaios individuais usam sketches de Arduino.

[Repositório original](https://github.com/joao555145/CODIGO-DOS-SENSORES) · [Commit consultado](https://github.com/joao555145/CODIGO-DOS-SENSORES/tree/7690e3f7ecc0f5b1005d5803e4620556c1516f25)

## Componentes

| Componente | Papel no protótipo |
| --- | --- |
| ESP8266 | Executa os exemplos MicroPython, lê os sensores e pode enviar dados pela rede. |
| PIR | Fornece uma saída digital usada para indicar movimento. |
| MQ-2 | Fornece a leitura relativa usada no acompanhamento de gases e fumaça. |
| ADS1015 | Converte a saída analógica do MQ-2 e fornece a leitura ao ESP8266 via I²C. |

## Qual exemplo usar

| Arquivo no repositório | Finalidade |
| --- | --- |
| `TESTAR A INTERNET DO ESP` | Verificar a conexão de rede do ESP8266. |
| `CODIGO FUNCIONAL DO PIR COM O ESP8266` | Testar o PIR separadamente. |
| `MQ2 FUNCIONANDO COM O ESP8266` | Testar MQ-2 e ADS1015 separadamente. |
| `CODIGO FUNCIONAL COM OS DOIS SENSORES` | Ler PIR e MQ-2 na mesma placa. |
| `BIBLIOTECA ADS1015` | Código da biblioteca importada pelos exemplos MicroPython como `ads1015`. |
| [Código dos sensores com o banco de dados](https://github.com/joao555145/CODIGO-DOS-SENSORES/blob/7690e3f7ecc0f5b1005d5803e4620556c1516f25/C%C3%B3digo%20dos%20sensores%20com%20o%20banco%20de%20dados) | Exemplo de leitura combinada e envio HTTP. |
| `PIR FUNCIONANDO COM O ARDUINO` e `MQ2 FUNCIONAND COM O ARDUINO` | Ensaios individuais para Arduino. |

## Como testar em bancada

Veja os circuitos do PIR e do MQ-2 com Arduino Uno nos [diagramas dos sensores](../README.md#diagramas-dos-sensores).

1. Prepare a placa ESP8266 com MicroPython e abra a conexão serial em uma ferramenta compatível. Para os exemplos do MQ-2, copie a biblioteca para a placa como `ads1015.py`.
2. Como os arquivos de origem não têm extensão, salve o exemplo escolhido como `.py` no ESP8266. Para os testes em Arduino, salve o exemplo como `.ino` no Arduino IDE e selecione a placa correspondente.
3. Confira a pinagem e os níveis elétricos dos módulos da bancada com a equipe. Teste o PIR e o ADS1015 separadamente e acompanhe as leituras no console antes de executar o exemplo combinado.
4. Para testar a rede e o envio, configure uma rede e um backend de desenvolvimento autorizados. Use os nomes de configuração do exemplo e mantenha credenciais fora do Git.

## Integração com o painel

O exemplo de envio disponível neste commit transmite um JSON com os valores `pir` e `mq2`. O [contrato consultado do JazzSecurity](https://github.com/joao555145/SEGURANCA-E-MONITORAMENTO-ESCOLAR/blob/c0f40da2d7070a5b4db55787135b6caf17e9c235/docs/API-CONTRACT.md) pede autenticação do dispositivo e uma lista `sensores[]` com identificadores, tipos, nomes, localizações e valores. O envio precisa ser adaptado ou substituído pela versão compatível que a equipe utilizou antes de validar evento e localização na web e no app.

[Voltar ao projeto Segurança e Monitoramento Escolar](../README.md)
