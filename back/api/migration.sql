-- Criação dos tipos ENUM

CREATE TYPE role_usuario AS ENUM (
    'cliente',
    'admin'
);

CREATE TYPE status_pedido_enum AS ENUM (
    'pendente',
    'pago',
    'pronto_retirada',
    'enviado',
    'entregue',
    'recusado',
    'cancelado'
);

CREATE TYPE tipo_entrega_enum AS ENUM (
    'superfrete',
    'melhorenvio',
    'uber_direct',
    'retirada_uber',
    'retirada_local'
);

CREATE TYPE tipo_cupom_enum AS ENUM (
    'percentual',
    'valor_fixo',
    'frete_gratis'
);

CREATE TYPE status_pagamento_enum AS ENUM (
    'pending',
    'in_process',
    'approved',
    'rejected',
    'cancelled',
    'refunded'
);

-- Criação das tabelas base

CREATE TABLE oauth_tokens (
    id SERIAL PRIMARY KEY,
    provedor VARCHAR(40) NOT NULL UNIQUE,
    access_token TEXT NOT NULL,
    refresh_token TEXT,
    expires_at TIMESTAMPTZ NOT NULL,
    updated_at TIMESTAMPTZ NOT NULL DEFAULT NOW()
);

CREATE TABLE usuarios (
    id SERIAL PRIMARY KEY,
    email VARCHAR(255) UNIQUE NOT NULL,
    password_hash VARCHAR(255) NOT NULL,
    role role_usuario NOT NULL DEFAULT 'cliente',
    nome_completo VARCHAR(255) NOT NULL,
    telefone VARCHAR(20) UNIQUE NOT NULL,
    cpf VARCHAR(14) UNIQUE NOT NULL,
    ativo BOOLEAN NOT NULL DEFAULT true,
    created_at TIMESTAMPTZ NOT NULL DEFAULT NOW(),
    updated_at TIMESTAMPTZ NOT NULL DEFAULT NOW()
);

CREATE TABLE categorias (
    id SERIAL PRIMARY KEY,
    nome VARCHAR(80) UNIQUE NOT NULL,
    slug VARCHAR(80) UNIQUE NOT NULL,
    guia_medidas_json JSONB,
    ativo BOOLEAN NOT NULL DEFAULT true,
    created_at TIMESTAMPTZ NOT NULL DEFAULT NOW(),
    updated_at TIMESTAMPTZ NOT NULL DEFAULT NOW()
);

CREATE TABLE cupons (
    id SERIAL PRIMARY KEY,
    codigo VARCHAR(40) UNIQUE NOT NULL,
    tipo tipo_cupom_enum NOT NULL,
    valor NUMERIC(10, 2) NOT NULL,
    valor_minimo_pedido NUMERIC(10, 2) NOT NULL DEFAULT 0.00,
    limite_usos INTEGER,
    usos_atuais INTEGER NOT NULL DEFAULT 0,
    valido_de TIMESTAMPTZ NOT NULL,
    valido_ate TIMESTAMPTZ NOT NULL,
    ativo BOOLEAN NOT NULL DEFAULT false,
    created_at TIMESTAMPTZ NOT NULL DEFAULT NOW(),
    updated_at TIMESTAMPTZ NOT NULL DEFAULT NOW()
);

CREATE TABLE password_reset_tokens (
    id SERIAL PRIMARY KEY,
    usuario_id INTEGER NOT NULL,
    token_hash VARCHAR(255) NOT NULL,
    expires_at TIMESTAMPTZ NOT NULL,
    used_at TIMESTAMPTZ,
    created_at TIMESTAMPTZ NOT NULL DEFAULT NOW(),
    CONSTRAINT fk_reset_tokens_usuario
        FOREIGN KEY (usuario_id) REFERENCES usuarios(id) ON DELETE CASCADE
);

CREATE TABLE enderecos (
    id SERIAL PRIMARY KEY,
    usuario_id INTEGER NOT NULL,
    apelido VARCHAR(50) NOT NULL,
    cep VARCHAR(9) NOT NULL,
    logradouro VARCHAR(255) NOT NULL,
    numero VARCHAR(20) NOT NULL,
    complemento VARCHAR(100),
    bairro VARCHAR(100) NOT NULL,
    cidade VARCHAR(100) NOT NULL,
    uf CHAR(2) NOT NULL,
    is_padrao BOOLEAN NOT NULL DEFAULT false,
    created_at TIMESTAMPTZ NOT NULL DEFAULT NOW(),
    updated_at TIMESTAMPTZ NOT NULL DEFAULT NOW(),
    CONSTRAINT fk_enderecos_usuario
        FOREIGN KEY (usuario_id) REFERENCES usuarios(id) ON DELETE CASCADE
);

-- Catálogo de produtos

CREATE TABLE produtos (
    id SERIAL PRIMARY KEY,
    categoria_id INTEGER NOT NULL,
    nome VARCHAR(180) NOT NULL,
    slug VARCHAR(180) UNIQUE NOT NULL,
    descricao TEXT,
    cor_principal VARCHAR(60),
    preco_base NUMERIC(10, 2) NOT NULL,
    preco_promocional NUMERIC(10, 2),
    peso_gramas INTEGER NOT NULL,
    altura_cm NUMERIC(6, 2) NOT NULL,
    largura_cm NUMERIC(6, 2) NOT NULL,
    comprimento_cm NUMERIC(6, 2) NOT NULL,
    destaque BOOLEAN NOT NULL DEFAULT false,
    ativo BOOLEAN NOT NULL DEFAULT true,
    created_at TIMESTAMPTZ NOT NULL DEFAULT NOW(),
    updated_at TIMESTAMPTZ NOT NULL DEFAULT NOW(),
    CONSTRAINT fk_produtos_categoria
        FOREIGN KEY (categoria_id) REFERENCES categorias(id)
);

CREATE TABLE produto_variantes (
    id SERIAL PRIMARY KEY,
    produto_id INTEGER NOT NULL,
    sku VARCHAR(60) UNIQUE NOT NULL,
    tamanho VARCHAR(20) NOT NULL,
    cor VARCHAR(60) NOT NULL,
    estoque INTEGER NOT NULL DEFAULT 0,
    preco_adicional NUMERIC(10, 2) NOT NULL DEFAULT 0.00,
    ativo BOOLEAN NOT NULL DEFAULT true,
    CONSTRAINT fk_variantes_produto
        FOREIGN KEY (produto_id) REFERENCES produtos(id) ON DELETE CASCADE
);

CREATE TABLE produto_imagens (
    id SERIAL PRIMARY KEY,
    produto_id INTEGER NOT NULL,
    url_imagem TEXT NOT NULL,
    ordem INTEGER NOT NULL DEFAULT 0,
    is_principal BOOLEAN NOT NULL DEFAULT false,
    CONSTRAINT fk_imagens_produto
        FOREIGN KEY (produto_id) REFERENCES produtos(id) ON DELETE CASCADE
);

-- Pedidos e pagamentos

CREATE TABLE pedidos (
    id SERIAL PRIMARY KEY,
    usuario_id INTEGER NOT NULL,
    endereco_id INTEGER,
    cupom_id INTEGER,
    status status_pedido_enum NOT NULL DEFAULT 'pendente',
    tipo_entrega tipo_entrega_enum NOT NULL,
    subtotal NUMERIC(10, 2) NOT NULL,
    valor_desconto NUMERIC(10, 2) NOT NULL DEFAULT 0.00,
    valor_frete NUMERIC(10, 2) NOT NULL DEFAULT 0.00,
    valor_total NUMERIC(10, 2) NOT NULL,
    codigo_rastreio VARCHAR(100),
    created_at TIMESTAMPTZ NOT NULL DEFAULT NOW(),
    updated_at TIMESTAMPTZ NOT NULL DEFAULT NOW(),
    CONSTRAINT fk_pedidos_usuario
        FOREIGN KEY (usuario_id) REFERENCES usuarios(id),
    CONSTRAINT fk_pedidos_endereco
        FOREIGN KEY (endereco_id) REFERENCES enderecos(id),
    CONSTRAINT fk_pedidos_cupom
        FOREIGN KEY (cupom_id) REFERENCES cupons(id)
);

CREATE TABLE pedido_itens (
    id SERIAL PRIMARY KEY,
    pedido_id INTEGER NOT NULL,
    variante_id INTEGER NOT NULL,
    quantidade INTEGER NOT NULL,
    preco_unitario NUMERIC(10, 2) NOT NULL,
    CONSTRAINT fk_itens_pedido
        FOREIGN KEY (pedido_id) REFERENCES pedidos(id) ON DELETE CASCADE,
    CONSTRAINT fk_itens_variante
        FOREIGN KEY (variante_id) REFERENCES produto_variantes(id)
);

CREATE TABLE pagamentos (
    id SERIAL PRIMARY KEY,
    pedido_id INTEGER NOT NULL,
    mp_payment_id VARCHAR(100) UNIQUE,
    metodo VARCHAR(40) NOT NULL,
    status_mp status_pagamento_enum NOT NULL DEFAULT 'pending',
    valor NUMERIC(10, 2) NOT NULL,
    qr_code TEXT,
    qr_code_base64 TEXT,
    payload_webhook JSONB,
    created_at TIMESTAMPTZ NOT NULL DEFAULT NOW(),
    updated_at TIMESTAMPTZ NOT NULL DEFAULT NOW(),
    CONSTRAINT fk_pagamentos_pedido
        FOREIGN KEY (pedido_id) REFERENCES pedidos(id) ON DELETE CASCADE
);

-- Engajamento, notificações e auditoria

CREATE TABLE avaliacoes (
    id SERIAL PRIMARY KEY,
    produto_id INTEGER NOT NULL,
    usuario_id INTEGER NOT NULL,
    nota INTEGER NOT NULL CHECK (nota BETWEEN 1 AND 5),
    comentario TEXT,
    aprovado BOOLEAN NOT NULL DEFAULT false,
    created_at TIMESTAMPTZ NOT NULL DEFAULT NOW(),
    CONSTRAINT fk_avaliacoes_produto
        FOREIGN KEY (produto_id) REFERENCES produtos(id) ON DELETE CASCADE,
    CONSTRAINT fk_avaliacoes_usuario
        FOREIGN KEY (usuario_id) REFERENCES usuarios(id) ON DELETE CASCADE
);

CREATE TABLE push_subscriptions (
    id SERIAL PRIMARY KEY,
    usuario_id INTEGER NOT NULL,
    endpoint TEXT NOT NULL UNIQUE,
    p256dh TEXT NOT NULL,
    auth TEXT NOT NULL,
    created_at TIMESTAMPTZ NOT NULL DEFAULT NOW(),
    CONSTRAINT fk_push_usuario
        FOREIGN KEY (usuario_id) REFERENCES usuarios(id) ON DELETE CASCADE
);

CREATE TABLE consentimentos (
    id SERIAL PRIMARY KEY,
    usuario_id INTEGER NOT NULL,
    tipo VARCHAR(60) NOT NULL,
    aceito BOOLEAN NOT NULL,
    ip_address VARCHAR(45),
    created_at TIMESTAMPTZ NOT NULL DEFAULT NOW(),
    CONSTRAINT fk_consentimentos_usuario
        FOREIGN KEY (usuario_id) REFERENCES usuarios(id) ON DELETE CASCADE
);

CREATE TABLE audit_logs (
    id SERIAL PRIMARY KEY,
    usuario_id INTEGER,
    acao VARCHAR(100) NOT NULL,
    entidade VARCHAR(60) NOT NULL,
    entidade_id INTEGER,
    detalhes JSONB,
    ip_address VARCHAR(45),
    created_at TIMESTAMPTZ NOT NULL DEFAULT NOW(),
    CONSTRAINT fk_audit_usuario
        FOREIGN KEY (usuario_id) REFERENCES usuarios(id) ON DELETE SET NULL
);
