# Continuum-Eve

Aplicação web em Angular e TypeScript para acompanhar a telemetria do robô do Projeto Éden e operar o controle remoto com uma conta administradora.

[Repositório original](https://github.com/User82bit/Continuum-Eve) · [Commit consultado](https://github.com/User82bit/Continuum-Eve/tree/5a67ccf9a102ef5c6e9248e8d2a8680a30756f8e)

## O que a web faz

| Área | Função |
| --- | --- |
| Entrada e perfil | Login, cadastro, recuperação de senha e acesso ao perfil. |
| Painel | Exibe estado da conexão e os indicadores que chegam pela API, como bateria, distância ultrassônica e contagem de plantas. |
| Controle | Tela restrita a contas administradoras, com integração a um controle compatível com o navegador. |
| UmbrellA | Assistente do Adan-Stella que usa um resumo da telemetria disponível para responder perguntas. O controle do robô segue o fluxo separado da interface de operação. |

## Como rodar

Use Git, Node.js 24 LTS e npm.

```bash
git clone https://github.com/User82bit/Continuum-Eve.git
cd Continuum-Eve
git checkout 5a67ccf9a102ef5c6e9248e8d2a8680a30756f8e
npm ci
```

Em `src/environments/environment.ts`, configure `apiBaseUrl` com a origem de um Adan-Stella de desenvolvimento fornecido pela equipe. Para um build de produção, confira também `src/environments/environment.prod.ts`. Com a API acessível e uma conta de testes, inicie a aplicação.

```bash
npm start
```

Abra [http://localhost:4200](http://localhost:4200). Use `npm run build` para gerar o build e `npm test` para rodar a suíte do projeto. No PowerShell, use `npm.cmd` se a execução de scripts estiver bloqueada.

## Onde mexer no código

- `src/app/app.routes.ts` define as rotas e as regras de acesso. `features/home/` e `features/controller/` contêm o painel e a tela de controle.
- `src/app/core/services/robot.service.ts` gerencia a conexão SignalR e trata os dados do robô. `gamepad.service.ts` lê o controle conectado ao navegador.
- `src/app/core/services/chatbot.service.ts` envia mensagens à UmbrellA. `auth.service.ts` gerencia o login na API.

## Como verificar

Entre em um ambiente de desenvolvimento, confira o estado de conexão e compare os indicadores com os dados enviados no teste. Verifique com a equipe a conta de operador e o ambiente de bancada antes de testar a tela de controle do robô.

[Voltar ao projeto Agrotec](../README.md)
