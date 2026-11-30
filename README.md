# Café Gatô — Coming soon

Landing page de pré-lançamento independente, sem bibliotecas, CDN, fontes externas ou instalação de pacotes. HTML semântico, CSS, SVG vetorial autoral e JavaScript nativo. Todas as animações são vetoriais e locais.

## Executar

Abra `index.html` diretamente no navegador ou, na pasta do projeto, execute `python -m http.server 8000` e acesse `http://localhost:8000`.

## Personalização antes da publicação

- Em `index.html`, procure `CONFIG` e preencha `instagram` com a URL HTTPS oficial. O link fica oculto enquanto não configurado.
- A assinatura tipográfica e símbolo de gato/xícara são provisórios; substitua o bloco `.brand` pelo logotipo oficial, quando disponível.
- Os metadados de título e descrição já estão presentes. Configure `og:url`, URL canônica e `og:image` absoluta após definir domínio e imagem oficial de compartilhamento.
- A paleta está nas variáveis CSS no início do arquivo. O texto e a duração do diálogo são ajustáveis no HTML e em `CONFIG`.

## Publicar

Hospede a pasta em qualquer servidor estático HTTPS. Netlify: arraste a pasta descompactada para https://app.netlify.com/drop. Vercel: importe um repositório contendo `index.html` e selecione framework Other, sem comando de build. Também funciona em hospedagem convencional: envie `index.html` para a raiz pública.

## Arquitetura

Máquina de estados: IDLE → PREPARING_COFFEE → REACTING → SHOWING_DIALOGUE → RETURNING_TO_IDLE → IDLE. Eventos de clique/teclado são aceitos somente durante PREPARING_COFFEE. Timers são encadeados e cancelados no pagehide; a página restaura o estado quando volta do cache de navegação. O diálogo fica visível por 4000 ms. Acessibilidade: botão nativo, foco visível, descrição SVG, região aria-live e suporte a movimento reduzido.

## Decisão técnica

React/Vite/Tailwind/Motion não foram utilizados porque o ambiente não permite baixar dependências npm. A implementação equivalente em tecnologias nativas foi escolhida para viabilizar execução e validação reais, além de eliminar dependências de runtime.
