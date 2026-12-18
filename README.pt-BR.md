# ara1974 · Honey and Bee Products Guide

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

![demo](assets/demo.gif)

<img src="assets/logo.svg" width="96" alt="logo">

**Variedades de mel, cristalização e harmonização — o pote, entendido.**

## O que faz

Guia variedades de mel (acácia, flor de laranjeira, silvestre, eucalipto, trigo-sarraceno, castanheiro): colheres e energia do pote, risco de cristalização por variedade, temperatura e idade, temperatura suave para reliquefazer e nota de harmonização para chá, queijo, iogurte ou forno.

## Demo (determinística, offline)

```bash
./bin/ara1974 demo
./bin/ara1974 honey exemplo/honey.json
```

```json
{
  "variety": "orange_blossom",
  "jar_g": 500.0,
  "tablespoons": 23.8,
  "kcal": 1520,
  "crystallization_risk_pct": 62,
  "risk_band": "high",
  "liquefy_c": 40,
  "pairing_score": 9,
  "flavor_intensity": 5,
  "warnings": [
    "infant",
    "no_medicinal",
    "crystallized_normal"
  ]
}
```

![Screenshot](assets/print.png)

Gráfico gerado pela própria ferramenta (`./bin/ara1974 grafico assets/grafico.svg`):

![grafico](assets/grafico.svg)

## Como rodar

```bash
./bin/ara1974 serve        # http://127.0.0.1:19740
./bin/ara1974 --version
make check
```

Depois abra o endereço impresso (só 127.0.0.1). A interface é trilíngue: inglês padrão, com seletor PT/ES e preferência salva.

## API local

| Endpoint | Descrição |
|---|---|
| `GET /api/health` | `{"ok":true,"agente":"ara1974","porta":19740}` |
| `GET /api/demo` | resultado determinístico da demo |
| `POST /api/honey` | cálculo principal, corpo JSON como `exemplo/honey.json` |

Todos os endpoints são JSON local; nada sai da sua máquina.

## Testes

```bash
make check
```

Os testes cobrem os cálculos centrais, validação, determinismo do gráfico, a página trilíngue (mesmas chaves i18n em EN/PT/ES) e os três READMEs.

## Privacidade

Local-first: só escuta em 127.0.0.1, zero dependências, sem CDN, sem telemetria, sem rede externa.

## Limites honestos

Orientação culinária apenas — mel é alimento, não remédio, e nenhuma alegação medicinal ou de saúde é feita aqui. Nunca dê mel a bebês com menos de 1 ano (risco de botulismo infantil). Cristalização é natural e não significa deterioração; reliquefaça com suavidade e evite superaquecer.

## Licença

MIT © 2026 allyxzs. Parte da família ARA (19xx — Comida, Sabor & Origens).
