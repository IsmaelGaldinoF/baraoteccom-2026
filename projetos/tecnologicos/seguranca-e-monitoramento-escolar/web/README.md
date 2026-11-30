# School Safe Web

Painel administrativo em React, TypeScript e Vite para acompanhar sensores e ocorrências. O backend JazzSecurity fornece os dados do monitoramento. O chat UmbrellA é uma integração opcional com o Adan-Stella.

[Repositório original](https://github.com/joao555145/SEGURANCA-E-MONITORAMENTO-ESCOLAR) · [Commit consultado](https://github.com/joao555145/SEGURANCA-E-MONITORAMENTO-ESCOLAR/tree/c0f40da2d7070a5b4db55787135b6caf17e9c235)

## O que o painel faz

- Autentica contas administrativas já provisionadas no JazzSecurity.
- Mostra o inventário de sensores, o estado de conexão e as leituras recentes. O painel refaz a consulta a cada dez segundos.
- Relaciona os eventos à localização dos sensores e mostra até 100 ocorrências recentes.
- Oferece uma área de conversa com a UmbrellA. Sem a origem do Adan-Stella configurada, o chat usa respostas demonstrativas.

## Como rodar

Requer Git, Node.js 24 LTS e npm.

```bash
git clone https://github.com/joao555145/SEGURANCA-E-MONITORAMENTO-ESCOLAR.git
cd SEGURANCA-E-MONITORAMENTO-ESCOLAR
git checkout c0f40da2d7070a5b4db55787135b6caf17e9c235
npm ci
```

Crie `.env.local` na raiz com base no `.env.example`.

| Variável | O que configurar |
| --- | --- |
| `VITE_API_BASE_URL` | Origem do JazzSecurity de desenvolvimento. Use `http://localhost:3001` se o backend estiver nessa porta e o navegador estiver no mesmo computador. |
| `VITE_UMBRELLA_API_BASE_URL` | Origem opcional do Adan-Stella para habilitar o chat real. Deixe sem valor para usar o chat demonstrativo. |

Use um ambiente de testes e uma conta fornecida pela equipe. Se o navegador estiver em outro dispositivo, informe o endereço do servidor acessível pela rede e autorize a origem do painel no CORS do backend. Mantenha segredos e o token do dispositivo no ambiente autorizado pela equipe.

```bash
npm run dev
npm run build
npm run lint
```

Abra a URL que o Vite mostrar. Após o build, `npm run preview` serve a versão compilada. No PowerShell, use `npm.cmd` se o terminal bloquear scripts.

## Onde mexer no código

| Caminho | Responsabilidade |
| --- | --- |
| `src/App.tsx` | Telas do painel, histórico e chat. |
| `src/services/authService.ts` | Login administrativo. |
| `src/services/monitoringService.ts` | Leitura e normalização de sensores, leituras e eventos do JazzSecurity. |
| `src/services/assistantService.ts` | Integração separada com o chat da UmbrellA. |
| [docs/API-CONTRACT.md](https://github.com/joao555145/SEGURANCA-E-MONITORAMENTO-ESCOLAR/blob/c0f40da2d7070a5b4db55787135b6caf17e9c235/docs/API-CONTRACT.md) | Contratos das integrações e requisitos do ESP. |

## Como verificar

1. Entre com uma conta de testes e confirme o inventário e as localizações retornadas pelo backend.
2. Gere uma leitura de demonstração no ambiente de testes e confira a atualização no painel e no histórico.
3. Se o Adan-Stella estiver configurado, teste uma conversa separadamente. Se o login ou a telemetria falhar, confira a URL da API e a sessão. Em caso de erro de rede, confira também o CORS.

[Voltar ao projeto Segurança e Monitoramento Escolar](../README.md)
