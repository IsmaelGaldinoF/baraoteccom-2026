# Tv Barão Web

Aplicação React com Vite para gerenciar comunicados e exibi-los nas TVs da escola. O painel grava os avisos no Supabase e a tela da TV mostra o conteúdo em rotação.

[Repositório original](https://github.com/gustavoluisx/projeto-tv-barao) · [Commit consultado](https://github.com/gustavoluisx/projeto-tv-barao/tree/a32b1efc10fd8de08cb098a631ab30e2bed885c5)

Veja as capturas da tela de exibição e do painel na [prévia do site](../README.md#prévia-do-site).

## Telas e funções

| Rota | O que faz |
| --- | --- |
| `/` | Tela de entrada com login e cadastro pelo Supabase Auth. |
| `/panel` | Painel com sessão para publicar e excluir avisos, selecionar layout, definir duração, anexar imagem ou vídeo e atualizar o letreiro. |
| `/tv` | Tela de exibição com relógio, letreiro e rotação de comunicados. A duração de cada aviso define o tempo em tela. A TV também recebe os comandos do aplicativo mobile. |

## Como rodar

Use Git, Node.js 24 LTS e npm.

```bash
git clone https://github.com/gustavoluisx/projeto-tv-barao.git
cd projeto-tv-barao
git checkout a32b1efc10fd8de08cb098a631ab30e2bed885c5
npm ci
```

Em `src/App.jsx`, configure a URL e a chave publicável de um projeto Supabase de testes. O painel precisa de uma conta de teste, da tabela `avisos` e do bucket `imagens-mural` configurado para as mídias dos avisos. Para usar a prévia e o controle remoto no [app mobile](../mobile/README.md), configure o mesmo Supabase nos dois componentes. As origens consultadas não incluem migrações do banco.

```bash
npm run dev       # Inicia o Vite
npm run lint      # Executa a análise estática
npm run build     # Gera dist/
npm run preview   # Abre uma prévia de dist/ depois do build
```

Abra a URL informada pelo Vite. No PowerShell, use `npm.cmd` se a execução de scripts estiver bloqueada.

## Onde mexer no código

| Caminho | Responsabilidade |
| --- | --- |
| `src/App.jsx` | Cliente Supabase e configuração das rotas. |
| `src/LoginScreen.jsx` | Formulário de entrada e cadastro. |
| `src/PanelScreen.jsx` | Publicação de avisos, mídia, letreiro e exclusão. |
| `src/TvScreen.jsx` | Layouts, rotação, busca periódica dos avisos e sincronização com o app via Realtime. |
| `vercel.json` | Reescrita para a entrada da aplicação ao abrir uma rota diretamente. |

## Como verificar

1. Abra `/panel` com uma conta fictícia e `/tv` em outra aba.
2. Publique dois avisos de teste com durações diferentes. Confira a ordem de exibição e o tempo que cada aviso permanece na tela.
3. Atualize o letreiro, teste um aviso com mídia e exclua um dos avisos de teste.
4. Com o app conectado ao mesmo projeto, teste avançar, pausar, retomar e fixar. A TV atualiza o app sobre qual aviso está no ar.

Se uma rota funcionar pela navegação mas retornar erro ao ser aberta diretamente em uma hospedagem, confira o redirecionamento das rotas para `index.html`.

[Voltar ao projeto Tv Barão](../README.md)
