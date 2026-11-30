# Ventol

Aplicativo Android em React Native e Expo para operar o robô do Projeto Éden. A interface reúne joystick, estado da conexão, telemetria, câmera e controles para atuadores disponíveis no protótipo.

[Repositório original](https://github.com/User82bit/Ventol) · [Commit consultado](https://github.com/User82bit/Ventol/tree/52427d45e32c48774f0b4f3df8533e058db4371f)

## Como o app se comunica

1. O operador entra com uma conta administradora do Adan-Stella. O token da sessão fica em memória durante o uso.
2. O app se conecta ao Adan-Stella via SignalR para enviar comandos e receber telemetria. O backend faz a ponte com o robô por MQTT.
3. A câmera usa um endereço de vídeo configurável. Seu funcionamento depende da disponibilidade do stream no ambiente de teste.

## Como rodar

Use Git, Node.js 24 LTS e npm. Para usar um emulador Android, configure o Android Studio e o SDK do Android. O projeto consultado usa Expo SDK 57.

```bash
git clone https://github.com/User82bit/Ventol.git
cd Ventol
git checkout 52427d45e32c48774f0b4f3df8533e058db4371f
npm install
```

O commit consultado usa `npm install` porque o `package-lock.json` está desatualizado em relação às dependências do projeto. A instalação pode atualizar esse arquivo na sua cópia local.

Crie um `.env.local` na raiz e configure o ambiente de testes fornecido pela equipe. Reinicie o Expo após editar o arquivo.

```dotenv
EXPO_PUBLIC_API_URL=https://api-de-teste.example
EXPO_PUBLIC_CAMERA_URL=https://camera-de-teste.example
```

A segunda variável é necessária para apontar a câmera a um stream de bancada quando houver um disponível. Use apenas URLs nessas variáveis públicas.

```bash
npm start
# Para abrir no Android configurado
npm run android
# Para checar os tipos
npx tsc --noEmit
```

No PowerShell, use `npm.cmd` e `npx.cmd` se houver bloqueio de scripts. Para gerar um APK interno, consulte o perfil `preview` em `eas.json` e as instruções do repositório original. Isso requer acesso ao projeto no Expo.

## Onde mexer no código

| Caminho | Responsabilidade |
| --- | --- |
| `src/screens/LoginScreen.tsx` | Entrada da conta administrativa. |
| `src/screens/DashboardScreen.tsx` | Estado da conexão, painel de operação e indicadores. |
| `src/components/` | Joystick, visualização da câmera e componentes de controle. |
| `src/services/robotConnection.ts` | Conexão SignalR para comandos e telemetria. |
| `src/config/environment.ts` | Endereços da API e da câmera. |

## Como verificar

Em uma bancada preparada pela equipe, valide primeiro o login, a conexão e os indicadores. Confira a câmera com um stream de teste. Para validar movimento ou atuadores, combine o ensaio e a parada de emergência com o responsável pelo protótipo.

[Voltar ao projeto Agrotec](../README.md)
