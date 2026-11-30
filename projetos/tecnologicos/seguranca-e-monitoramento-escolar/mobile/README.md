# SchoolSafe App

Aplicativo Expo e React Native para acompanhar o monitoramento escolar no celular. O JazzSecurity fornece o inventário de sensores e os eventos. A atualização automática ocorre a cada dez segundos.

[Repositório original](https://github.com/Rafael11100/SchoolSafe-App) · [Commit consultado](https://github.com/Rafael11100/SchoolSafe-App/tree/5aabb21d01a1855131242571ecb5742f1ba94878)

## Telas

| Tela | Função |
| --- | --- |
| Login | Abre uma sessão com uma conta administrativa cadastrada no JazzSecurity. |
| Início | Mostra a situação da conexão, a última sincronização, um resumo de alertas e a planta baixa interativa. |
| Movimento e fumaça | Reúne os dispositivos por tipo. A planta agrupa marcadores por área, enquanto os cartões exibem cada sensor individualmente. |
| Registros | Exibe o histórico recente do backend para consulta. |

## Como rodar

Use Git, Node.js 24 LTS e npm. Para abrir no celular, use um cliente compatível com o Expo SDK 58. Para o emulador Android, configure o Android Studio.

```bash
git clone https://github.com/Rafael11100/SchoolSafe-App.git
cd SchoolSafe-App
git checkout 5aabb21d01a1855131242571ecb5742f1ba94878
npm ci
```

Copie `.env.example` para `.env.local`. Configure `EXPO_PUBLIC_JAZZSECURITY_URL` com um JazzSecurity de testes e use uma conta autorizada pela equipe. A configuração de exemplo indica um ambiente publicado, por isso substitua a URL antes de testar.

| Onde o app roda | Exemplo quando o backend escuta na porta 3001 |
| --- | --- |
| Emulador Android | `http://10.0.2.2:3001` |
| Simulador iOS ou Expo Web na mesma máquina | `http://localhost:3001` |
| Celular físico | `http://IP-DO-COMPUTADOR:3001` |

```bash
npm start
npm run android
npm run web
npx tsc --noEmit
npm run lint
```

Use `npm run android` ou `npm run web` para abrir a plataforma desejada. No PowerShell, use `npm.cmd` e `npx.cmd` se a execução de scripts estiver bloqueada. O script `npm run build:android:apk` usa o perfil de teste do EAS Build e requer acesso ao projeto Expo.

## Onde mexer no código

- `src/app/` contém a tela de login e as rotas de painel, listas e histórico.
- `src/context/auth-context.tsx` controla a sessão. `src/context/alerts-context.tsx` consulta sensores e eventos, normaliza os dados e calcula o estado da conexão.
- `src/components/schoolsafe/` concentra a planta, os marcadores e os cartões. `src/constants/` contém referências de áreas e do tema.

## Como verificar

Entre no ambiente de testes, compare a localização de um sensor no mapa e no cartão, confirme a última sincronização e confira um evento no histórico. Se o app e a web apontarem para o mesmo backend de testes, compare os registros nas duas interfaces.

[Voltar ao projeto Segurança e Monitoramento Escolar](../README.md)
