# Max Concretos

Site estático institucional, responsivo, pronto para a Vercel.

## Rodar localmente

    python tools/serve.py

Abra http://localhost:8127

## Editar

- Contatos e domínio: `CONFIG` em `content.py`
- Produtos, serviços e dúvidas: `content.py`
- Fotos: `fotos.py` (ou coloque `assets/fotos/<chave>.jpg`)

Depois de editar, gere as páginas com `python build.py` e faça o commit.

## Publicar

Importe o repositório na Vercel com o preset "Other", sem comando de build.

## Pendências antes de ir ao ar

- Preencher WhatsApp, telefone, e-mail e endereço (sem eles o pedido de orçamento não é enviado)
- Confirmar o catálogo de produtos e serviços
- As fotos são ilustrativas (Unsplash)
