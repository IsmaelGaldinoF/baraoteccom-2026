# Tv Barão

O **Tv Barão** transforma as TVs da escola em um **mural digital de comunicados**. Ele leva avisos sobre atividades, eventos e mudanças de rotina aos pontos de circulação, para que estudantes, professores e funcionários vejam informações da escola durante o dia.

A equipe que cuida dos avisos pode publicar pelo painel web ou pelo celular. A tela de exibição alterna os comunicados e mostra um letreiro no rodapé. Quando um aviso precisa de atenção por mais tempo, o app permite pausar a rotação ou fixar a mensagem na TV.

## Prévia do site

### Tela de exibição

É a tela que fica aberta nas TVs da escola. A captura mostra o comunicado em destaque, o relógio e o letreiro de avisos no rodapé.

![Tela da Tv Barão com um comunicado de boas-vindas, relógio e letreiro de avisos](imagens/tela-tv.png)

### Painel de publicação

É onde a equipe prepara os comunicados, escolhe o layout e a duração na TV e atualiza o letreiro. O painel também lista os avisos cadastrados.

![Painel web da Tv Barão com formulário de comunicado, controle do letreiro e lista de avisos](imagens/painel-web.png)

## Componentes

| Componente | Função | Código-fonte |
| --- | --- | --- |
| [Aplicativo mobile](mobile/README.md) | Publica avisos com foto, atualiza o letreiro, mostra uma prévia e controla o aviso no ar. | [React Native e Expo](https://github.com/Ruivo022/tv-barao-mobile) · [commit consultado](https://github.com/Ruivo022/tv-barao-mobile/tree/b713d1ca2bdfecc474f3e229550ac66933419563) |
| [Aplicação web](web/README.md) | Oferece um painel de publicação e uma tela de TV com rotação de avisos, relógio e letreiro. | [React e Vite](https://github.com/gustavoluisx/projeto-tv-barao) · [commit consultado](https://github.com/gustavoluisx/projeto-tv-barao/tree/a32b1efc10fd8de08cb098a631ab30e2bed885c5) |

## Como as partes se conectam

1. Uma pessoa autorizada entra pelo Supabase Auth e publica um aviso pelo painel ou pelo app. A publicação grava o conteúdo na tabela `avisos` e, quando há mídia enviada, a aplicação guarda o arquivo no Storage.
2. A rota `/tv` consulta os avisos, alterna os conteúdos pela duração de cada item e apresenta o letreiro no rodapé.
3. O celular envia comandos de controle pelo Supabase Realtime. A tela da TV informa o aviso ativo e o estado da exibição para manter a prévia do app atualizada.

## Como rodar o conjunto

1. Prepare um Supabase de desenvolvimento com a equipe responsável. Combine uma conta de testes, a estrutura da tabela, o bucket de mídia e as permissões de acesso. As origens consultadas não trazem migrações para recriar esse ambiente.
2. Siga o [guia web](web/README.md) para instalar as dependências, iniciar o Vite e abrir `/panel` e `/tv`.
3. Siga o [guia mobile](mobile/README.md) para instalar o app de desenvolvimento e apontá-lo para o mesmo Supabase.
4. Publique um aviso de teste, confira a exibição na TV e teste o letreiro e o controle remoto. Os guias têm os comandos e os passos de verificação de cada componente.

## Como contribuir

Para alterações de código, use o repositório de origem do componente. Para corrigir a documentação ou incluir materiais da feira, siga o [guia de contribuição do acervo](../../../CONTRIBUTING.md).

Os commits acima identificam as versões usadas para escrever estes guias. A confirmação do que foi apresentado na feira e o envio dos materiais da apresentação ficam pendentes.

[Voltar ao catálogo](../../../README.md)
