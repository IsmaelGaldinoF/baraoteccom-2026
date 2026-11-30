# irrigatech Mobile

Aplicativo React Native com TypeScript, Expo e Expo Router para acompanhar plantas, sensores e irrigação. A tela inicial reúne dados de monitoramento e controles de irrigação. A seção **Plantas** permite consultar e cadastrar plantas e associá-las a zonas e sensores.

[Repositório original](https://github.com/Eli0708-bit/IrrigaTechApp) · [Versão consultada, `03b0556`](https://github.com/Eli0708-bit/IrrigaTechApp/tree/03b05563bff418c496a250e262ce21f4154fa5ed)

## Executar em desenvolvimento

Use Node.js 24 LTS e npm. Para testar no celular, use um cliente Expo compatível com o SDK 58. Para abrir em um emulador Android, configure o Android Studio e o SDK do Android.

```bash
git clone https://github.com/Eli0708-bit/IrrigaTechApp.git
cd IrrigaTechApp
git checkout 03b05563bff418c496a250e262ce21f4154fa5ed
```

O cliente Supabase está em `app/src/services/supabase.ts`. Antes de testar, configure a URL e a chave publicável de um ambiente de testes preparado pela equipe. O repositório consultado não traz migrações SQL para recriar o banco. Use dados fictícios e mantenha o hardware de produção fora do ambiente de testes.

```bash
npm ci
npm start
```

Use `npm run android` para abrir no emulador e `npm run lint` para análise estática. No PowerShell, use `npm.cmd` se a execução de scripts estiver bloqueada. O comando `npm run web` abre a versão do aplicativo pelo Expo no navegador.

## Roteiro de verificação

1. Entre com um usuário de teste e confira se o painel exibe as leituras disponíveis.
2. Cadastre uma planta em uma zona de teste e confira a associação ao sensor.
3. Com um dispositivo de bancada ou simulador, verifique se a solicitação de irrigação aparece no painel.

[Voltar ao projeto irrigatech](../README.md)
