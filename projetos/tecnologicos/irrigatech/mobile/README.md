# irrigatech Mobile

Aplicativo React Native com TypeScript, Expo SDK 58 e Expo Router para acompanhar plantas e consultar leituras de sensores de irrigação.

[Repositório original](https://github.com/Eli0708-bit/IrrigaTechApp) · [Commit consultado](https://github.com/Eli0708-bit/IrrigaTechApp/tree/03b05563bff418c496a250e262ce21f4154fa5ed)

## O que o aplicativo faz

| Área | Funcionalidade na versão consultada |
| --- | --- |
| Home | Mostra a última leitura de até três sensores de umidade e um valor de luminosidade. Permite atualizar a consulta manualmente e acompanha novas leituras pelo Supabase Realtime. |
| Irrigação | O botão de irrigação e a opção automática mudam temporariamente o estado da interface. O acionamento físico da bomba é feito separadamente pelo [firmware do ESP8266](../esp8266.py), com base na umidade média. |
| Plantas | Lista os registros do app. O cadastro grava uma zona e um sensor vinculado e tenta criar uma leitura inicial de exemplo. |
| Cadastro, login e perfil | O cadastro e a sessão do app usam armazenamento local no aparelho. Use uma conta fictícia com uma senha exclusiva para testar esse protótipo. |

## Como rodar

Use Git, Node.js 24 LTS e npm. Para usar a câmera de QR Code do Expo, mantenha o computador e o celular na mesma rede e use um cliente compatível com o SDK do projeto. Para o emulador Android, configure o Android Studio.

```bash
git clone https://github.com/Eli0708-bit/IrrigaTechApp.git
cd IrrigaTechApp
git checkout 03b05563bff418c496a250e262ce21f4154fa5ed
npm ci
```

Antes de abrir o app, informe a URL e a chave publicável de um Supabase de desenvolvimento em `app/src/services/supabase.ts`. Solicite à equipe a configuração do banco e as permissões de teste. A origem não apresenta migrações SQL para montar uma réplica completa a partir do Git.

```bash
npm start         # Abre o Expo e mostra as opções de execução
npm run android   # Abre no emulador ou dispositivo Android configurado
npm run web       # Abre a versão Expo do app no navegador
npm run lint      # Executa a análise estática
```

No PowerShell, use `npm.cmd` se a execução de scripts estiver bloqueada. O comando `npm run web` executa este mesmo app no navegador. A equipe também mantém um [site de apresentação e demonstração](../web/README.md), com um painel alimentado por uma API simulada.

## Onde mexer no código

| Caminho | Responsabilidade |
| --- | --- |
| `app/(tabs)/index.tsx` | Consulta a tabela `irrigacao`, acompanha inserções via Realtime e mantém o estado visual da irrigação. |
| `app/(tabs)/Planta.tsx` e `app/cadastro-planta.tsx` | Lista e formulário de plantas. O cadastro usa `zonas`, `sensores` e `leituras_iot`. |
| `app/login.tsx`, `app/cadastro.tsx` e `app/(tabs)/perfil.tsx` | Fluxo de conta local com AsyncStorage. |
| `app/src/services/supabase.ts` | Inicialização do cliente usado pelas telas que consultam e gravam dados. |

## Como verificar

1. Cadastre uma conta fictícia no próprio app e confirme que consegue entrar e abrir o perfil.
2. Prepare uma leitura fictícia no ambiente de testes e confira a umidade e a luminosidade na Home. Adicione outra leitura para conferir a atualização em tempo real.
3. Cadastre uma planta de teste e confira a zona e o sensor associados. A leitura inicial criada pelo cadastro usa um valor de exemplo.
4. Acione **Irrigar agora** e observe a mudança temporária na interface. A validação com hardware depende de uma integração de acionamento.

Se a Home estiver sem dados, confira a conexão, as permissões de leitura e a presença de registros em `irrigacao`. Se a atualização manual funcionar e a automática não, confira a configuração do Realtime no ambiente de testes.

[Voltar ao projeto irrigatech](../README.md)
