# Tv Barão Web

Aplicação React com Vite que reúne o painel de publicação e a tela de exibição dos comunicados da escola.

[Repositório original](https://github.com/gustavoluisx/projeto-tv-barao) · [Versão consultada, `a32b1ef`](https://github.com/gustavoluisx/projeto-tv-barao/tree/a32b1efc10fd8de08cb098a631ab30e2bed885c5)

## Executar em desenvolvimento

Use Node.js 24 LTS e npm.

```bash
git clone https://github.com/gustavoluisx/projeto-tv-barao.git
cd projeto-tv-barao
git checkout a32b1efc10fd8de08cb098a631ab30e2bed885c5
```

A versão consultada inicializa o cliente Supabase em `src/App.jsx`. Antes de executar, configure nesse arquivo a URL e a chave publicável de um projeto de testes. Use o mesmo ambiente no [app mobile](../mobile/README.md) para conferir a integração.

```bash
npm ci
npm run dev
```

Abra a URL que o Vite indicar no terminal. No PowerShell, use `npm.cmd` se a execução de scripts estiver bloqueada.

| Rota | Função |
| --- | --- |
| `/` | Tela de login. |
| `/panel` | Painel para publicar e gerenciar avisos. |
| `/tv` | Tela de exibição que alterna os avisos e mostra o letreiro. |

Use `npm run lint` para rodar a análise estática e `npm run build` para gerar o bundle. Para conferir o fluxo, abra `/tv` e publique um aviso fictício pelo painel com uma conta de testes autorizada.

[Voltar ao projeto Tv Barão](../README.md)
