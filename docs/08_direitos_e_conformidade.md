# Direitos e conformidade

Este documento orienta o que pode e o que não pode aparecer nos episódios. Não é parecer jurídico: em caso de dúvida antes de monetizar, consulte um advogado de propriedade intelectual.

## Marcas e franquias de jogos

- O gênero "jogo de mundo aberto" é livre. Nomes e elementos de franquias, não.
- **Não usar:** "GTA", "Grand Theft Auto", "Rockstar", nomes de cidades fictícias de franquias, logotipos, fontes, ícones de interface, personagens ou trilhas de jogos existentes.
- A decisão D3 removeu a frase "dentro do universo GTA" do painel de referência da identidade oficial. O painel fica arquivado em `biblioteca/moodboard/` somente como inspiração interna e nunca deve ser publicado.
- O validador bloqueia esses termos em textos e prompts (`config/qualidade.json`, chave `termos_proibidos`).

## Marcas comerciais

- Carros, motos, barcos e helicópteros são fictícios: sem logotipos, grades ou formatos que identifiquem um modelo real.
- Roupas, bebidas e produtos sem marca visível.

## Monumentos e lugares

- Paisagens e arquitetura de lugares públicos podem ser representadas.
- Atenção especial: o uso comercial da imagem do **Cristo Redentor** é controlado pela Arquidiocese do Rio de Janeiro. Antes de monetizar episódios com ele em destaque, confirme as condições de uso.
- Outros monumentos com obra de artista identificável podem ter regras parecidas: anote no briefing e verifique antes da publicação.

## Pessoas

- Nenhum personagem pode reproduzir o rosto, a voz ou o nome de pessoa real sem autorização por escrito.
- Figurantes gerados devem ser genéricos.

## Referências visuais e áudio

- Toda imagem de referência baixada precisa de origem e licença anotadas em `episodios/<EP>/referencias/fontes.md`.
- Referência serve para pesquisa; não use imagem de terceiros como entrada de gerador ou como parte do vídeo sem licença que permita isso.
- Trilhas e efeitos sonoros somente de bibliotecas com licença comercial ou criação própria.

## Geradores de IA

- Leia os termos de uso de cada ferramenta antes de usar comercialmente o que ela gera.
- Registre em `geracoes/` qual ferramenta, versão e prompt produziram cada arquivo.
