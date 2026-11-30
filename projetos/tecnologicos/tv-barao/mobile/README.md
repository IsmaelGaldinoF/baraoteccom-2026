# Tv Barão Mobile

Aplicativo React Native com Expo SDK 58 para publicar comunicados, atualizar o letreiro e controlar a exibição do [Tv Barão Web](../web/README.md).

[Repositório original](https://github.com/Ruivo022/tv-barao-mobile) · [Commit consultado](https://github.com/Ruivo022/tv-barao-mobile/tree/b713d1ca2bdfecc474f3e229550ac66933419563)

## O que cada tela faz

| Tela | Função |
| --- | --- |
| Login | Inicia a sessão pelo Supabase Auth. O app também oferece desbloqueio biométrico em aparelhos compatíveis. |
| Controle | Mostra uma prévia do aviso e permite avançar, voltar, pausar, retomar ou fixar a exibição. Com a TV conectada, a prévia acompanha o estado enviado pela tela web. |
| Publicar | Cria um aviso com título, descrição e layout. Quando há foto, é possível usar a câmera ou a galeria, ajustar o recorte e enviar a imagem. |
| Alertas | Consulta, publica e remove mensagens do letreiro inferior da TV. |
| Gerenciar | Lista os avisos cadastrados e reúne as operações de manutenção disponíveis no aplicativo. |

## Como rodar

Use Git, Node.js 24 LTS e npm. Para executar em um aparelho, mantenha-o na mesma rede do computador e use um cliente compatível com o SDK Expo do projeto. Para executar em um emulador Android, configure o Android Studio e o SDK do Android.

```bash
git clone https://github.com/Ruivo022/tv-barao-mobile.git
cd tv-barao-mobile
git checkout b713d1ca2bdfecc474f3e229550ac66933419563
npm ci
```

Configure em `src/services/supabase.js` a URL e a chave publicável de um ambiente de testes. Use o mesmo ambiente na web, com uma conta de teste, a tabela `avisos`, o bucket `imagens-mural` e as permissões necessárias para os fluxos que serão testados.

```bash
npm start
# Alternativas de execução
npm run android
npm run web
```

No PowerShell, use `npm.cmd` e `npx.cmd` se a execução de scripts estiver bloqueada. Use `npx expo export --platform all` para verificar a exportação dos bundles JavaScript e dos assets. O perfil `preview` em `eas.json` configura a geração de APK Android para distribuição interna via EAS Build.

## Onde mexer no código

- `App.js` e `src/navigation/AppNavigator.jsx` organizam a sessão e a navegação.
- `src/screens/` contém as telas. `src/components/` contém a prévia da TV e o recorte de fotos.
- `src/services/publishService.js` prepara a foto, envia ao Storage e grava o aviso. `src/services/letreiroService.js` cuida das mensagens do rodapé.
- `src/services/remoteControl.js` mantém a comunicação em tempo real com a TV. `src/services/supabase.js` inicializa o cliente.

## Teste integrado

1. Abra a rota `/tv` da aplicação web e entre no app com uma conta de testes.
2. Publique um aviso fictício com foto e confirme que aparece no mural.
3. Publique um segundo aviso e teste avançar, voltar, pausar, fixar e retomar. Confira a mudança na TV e na prévia do app.
4. Atualize o letreiro e remova os dados de teste ao terminar.

Se a prévia aparecer e o controle falhar, confira se a rota `/tv` está aberta e se app e web usam o mesmo Supabase. Se a publicação falhar, confira a sessão e as permissões da tabela e do Storage.

[Voltar ao projeto Tv Barão](../README.md)
