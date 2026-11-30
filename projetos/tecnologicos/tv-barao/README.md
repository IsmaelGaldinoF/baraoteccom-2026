# Tv Barão

O Tv Barão é um mural digital para os comunicados da escola. A equipe criou uma aplicação web para publicar avisos e exibi-los nas TVs, além de um aplicativo mobile para gerenciar os comunicados e controlar o que está no ar.

## Componentes

| Componente | O que faz | Código-fonte |
| --- | --- | --- |
| [Aplicativo mobile](mobile/README.md) | Publica avisos e alertas, atualiza o letreiro e controla a exibição. Usa React Native e Expo. | [Ruivo022/tv-barao-mobile](https://github.com/Ruivo022/tv-barao-mobile) |
| [Aplicação web](web/README.md) | Reúne o painel de gestão e a tela da TV. Usa React e Vite. | [gustavoluisx/projeto-tv-barao](https://github.com/gustavoluisx/projeto-tv-barao) |

## Como as partes se conectam

O app e a web compartilham um projeto Supabase. O Auth gerencia o acesso às ferramentas de publicação. Os comunicados ficam na tabela `avisos`, e as imagens e os vídeos ficam no Storage. A TV usa o Realtime para receber comandos do app e informar qual aviso está exibindo.

## Como continuar o projeto

1. Siga os guias da [web](web/README.md) e do [mobile](mobile/README.md). Cada página registra o commit consultado e os comandos do projeto.
2. Peça à equipe responsável a configuração de um Supabase de testes, com contas de teste, estrutura do banco, Storage e permissões. As duas origens consultadas não incluem migrações para reproduzir esse ambiente.
3. Valide o fluxo completo com um aviso fictício. Publique pelo painel ou pelo app, confira a tela da TV e teste o controle remoto.
4. Use o repositório de origem do componente para propor mudanças de código. Para complementar esta documentação ou enviar materiais da feira, siga o [guia de contribuição do acervo](../../../CONTRIBUTING.md).

## Registro da feira

Os links registram os repositórios e as versões consultadas para esta documentação. A confirmação da versão exibida na feira e o envio dos materiais da apresentação ficam pendentes.

[Voltar ao catálogo](../../../README.md)
