# irrigatech Web

Site de apresentação e demonstração do irrigatech. A página explica a proposta de irrigação inteligente, o uso de sensores, a economia de água e as aplicações do projeto. O painel interativo demonstra como leituras podem aparecer em um navegador.

[Repositório original](https://github.com/brunosilvavieira1901/projeto-irrigacao-2026) · [Commit consultado](https://github.com/brunosilvavieira1901/projeto-irrigacao-2026/tree/ae2a01cbc5c942d9414b65689bfe547b34e55a1c)

## O que funciona nesta versão

| Parte | Comportamento |
| --- | --- |
| Site | Apresenta a proposta, a arquitetura descrita pela equipe, o cronograma, a equipe e as perguntas frequentes. |
| Painel | Consulta a API ao abrir a página e a cada três segundos. Atualiza umidade do solo, temperatura e consumo de água. |
| API | A rota `GET /api/sensores` gera valores simulados a cada requisição e retorna os indicadores, o status e o horário. |
| Irrigação manual | O botão muda o estado visual do painel. O fluxo de demonstração termina na interface. |

A web usa dados simulados do servidor Express. O app mobile consulta seu próprio ambiente Supabase, como descrito no [guia mobile](../mobile/README.md).

## Como rodar

Tenha Git e Node.js instalado. O Express 5 exige Node.js 18 ou superior. Use uma versão LTS ativa, como Node.js 24.

```bash
git clone https://github.com/brunosilvavieira1901/projeto-irrigacao-2026.git
cd projeto-irrigacao-2026
git checkout ae2a01cbc5c942d9414b65689bfe547b34e55a1c
npm ci
npm run dev
```

Abra [http://localhost:3000](http://localhost:3000) no navegador. O comando inicia o Express com o Nodemon. Para rodar sem recarregamento automático, use `node server.js`. No PowerShell, use `npm.cmd` se a execução de scripts estiver bloqueada.

Para reproduzir a demonstração conforme o código atual, use a porta 3000. O servidor aceita a variável `PORT`, mas o JavaScript do painel aponta para `http://localhost:3000/api/sensores`. Para rodar em outra porta ou publicar o site em outra máquina, ajuste a consulta em `public/js/main.js` para usar o caminho relativo `/api/sensores`, com a página e a API servidas pelo mesmo Express.

## Como verificar

1. Abra a página e vá ao painel. Os indicadores devem ser preenchidos e consultados novamente a cada três segundos.
2. Abra [http://localhost:3000/api/sensores](http://localhost:3000/api/sensores) para ver a resposta JSON. Recarregue para obter uma nova amostra simulada.
3. Clique em **Ativar Agora** para verificar a mudança de estado do botão.

## Onde mexer no código

| Arquivo | Responsabilidade |
| --- | --- |
| `server.js` | Serve a página e gera a resposta da API de sensores. |
| `public/index.html` | Conteúdo, estrutura do painel e interações da página, como carrossel e botão de irrigação. |
| `public/js/main.js` | Consulta periódica à API e atualização dos indicadores. |
| `public/css/style.css` | Folha de estilos vinculada pela página. |

[Voltar ao projeto irrigatech](../README.md)
