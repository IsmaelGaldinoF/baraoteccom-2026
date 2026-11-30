# EcoGuard para celular e navegador

O EcoGuard é um painel de monitoramento do ZEWA construído com React Native, Expo e Expo Router. A mesma base atende o Android e a web. A interface acompanha as leituras de temperatura, umidade do ar e fumaça por zona.

[Repositório original](https://github.com/Well-jr-011/EcoGuard) · [Commit consultado](https://github.com/Well-jr-011/EcoGuard/tree/6aecf7cc95eaa73769e0266ed9d4c926a34a858e)

## O que o código reúne

| Parte | Função |
| --- | --- |
| Painel e levantamento | Consultam a tabela `leituras` no Supabase e apresentam os indicadores e gráficos. |
| Histórico | Permite consultar leituras registradas anteriormente. |
| Configurações | Reúne preferências e dados do usuário usados pela interface. |
| Servidor Python | Recebe leituras do ESP em `POST /dados` e as encaminha ao Supabase. |

## Como executar

Use Git, Node.js 24 LTS e npm. Para o Android, instale também o Android Studio e configure o SDK do Android. O commit consultado usa Expo SDK 57.

```bash
git clone https://github.com/Well-jr-011/EcoGuard.git
cd EcoGuard
git checkout 6aecf7cc95eaa73769e0266ed9d4c926a34a858e
npm install
```

Use `npm install` nesta revisão. O teste de instalação determinística com `npm ci` acusou dependências ausentes no lockfile. Antes de testar a interface com dados, ajuste `lib/supabase.ts` para um Supabase de desenvolvimento autorizado e confirme a estrutura da tabela `leituras` com a equipe.

```bash
npm run web        # abre o painel no navegador
npm run android    # compila e abre a versão Android no ambiente configurado
```

Para abrir o Expo sem selecionar uma plataforma de início, use `npm start`. No PowerShell, use `npm.cmd` se houver bloqueio de scripts. O repositório também oferece `npm run predeploy` para exportar a web para `dist/`.

## Como verificar as leituras

1. Confirme o endereço e a configuração do servidor de testes em [`servidor_esp.py`](https://github.com/Well-jr-011/EcoGuard/blob/6aecf7cc95eaa73769e0266ed9d4c926a34a858e/servidor_esp.py). Ele usa Python 3 e a biblioteca `requests`. Use as credenciais do ambiente de desenvolvimento e mantenha os valores privados fora do Git.
2. Envie dados de bancada autorizados com o mesmo formato esperado pela rota `/dados`. O servidor consulta campos como `temp_zona1`, `umidade_zona1` e `fumaca_zona1`, com campos correspondentes para a zona 2.
3. Confira se a leitura chega ao Supabase e aparece no painel e no histórico. Compare o valor, o horário e a zona mostrados no aplicativo e na web.

Os arquivos de tela ficam em `app/`. O cliente de dados usado nessas rotas fica em `lib/supabase.ts`. O TypeScript da versão consultada ainda aponta problemas de ícones e diferenças entre maiúsculas e minúsculas em imports da base de navegação.

[Voltar ao ZEWA e ao diagrama do ESP8266](../README.md#diagrama-do-esp8266)
