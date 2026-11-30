# Tv Barão Mobile

Aplicativo React Native com Expo para administrar os comunicados exibidos nas TVs da escola. O app tem telas de controle da exibição, publicação, alertas e gerenciamento de avisos.

[Repositório original](https://github.com/Ruivo022/tv-barao-mobile) · [Versão consultada, `b713d1c`](https://github.com/Ruivo022/tv-barao-mobile/tree/b713d1ca2bdfecc474f3e229550ac66933419563)

## Executar em desenvolvimento

Use Node.js 24 LTS e npm. Para testar em um aparelho, use um cliente Expo compatível com o SDK 58 do projeto. Para abrir no emulador Android, use o Android Studio com o SDK configurado.

```bash
git clone https://github.com/Ruivo022/tv-barao-mobile.git
cd tv-barao-mobile
git checkout b713d1ca2bdfecc474f3e229550ac66933419563
```

A versão consultada aponta para o Supabase da equipe em `src/services/supabase.js`. Antes de executar, configure nesse arquivo a URL e a chave publicável de um projeto de testes. Para verificar o controle remoto, a [aplicação web](../web/README.md) deve usar o mesmo ambiente de testes.

```bash
npm ci
npm start
```

No PowerShell, use `npm.cmd` se a execução de scripts estiver bloqueada. O projeto também oferece `npm run android` e `npm run web`. A exportação JavaScript pode ser verificada com `npx expo export --platform all`.

## Testar o fluxo com a web

Abra a tela `/tv` na web. Entre no app com uma conta de testes autorizada, publique um aviso fictício e confirme a exibição na TV. Na tela **Controle**, verifique se a prévia acompanha o aviso no ar e se os comandos de avançar, pausar e retomar funcionam. Confira também o gerenciamento e a atualização do letreiro.

[Voltar ao projeto Tv Barão](../README.md)
