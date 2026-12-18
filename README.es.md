# ara1974 · Honey and Bee Products Guide

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

![demo](assets/demo.gif)

<img src="assets/logo.svg" width="96" alt="logo">

**Variedades de miel, cristalización y maridaje: el tarro, entendido.**

## Qué hace

Guía variedades de miel (acacia, azahar, silvestre, eucalipto, trigo sarraceno, castaño): cucharadas y energía del tarro, riesgo de cristalización por variedad, temperatura y edad, temperatura suave para reliquificar y nota de maridaje para té, queso, yogur u horno.

## Demo (determinista, sin conexión)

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

Gráfico generado por la propia herramienta (`./bin/ara1974 grafico assets/grafico.svg`):

![grafico](assets/grafico.svg)

## Cómo ejecutarlo

```bash
./bin/ara1974 serve        # http://127.0.0.1:19740
./bin/ara1974 --version
make check
```

Luego abre la dirección impresa (solo 127.0.0.1). La interfaz es trilingüe: inglés por defecto, con selector PT/ES y preferencia guardada.

## API local

| Endpoint | Descripción |
|---|---|
| `GET /api/health` | `{"ok":true,"agente":"ara1974","porta":19740}` |
| `GET /api/demo` | resultado determinista de la demo |
| `POST /api/honey` | cálculo principal, cuerpo JSON como `exemplo/honey.json` |

Todos los endpoints son JSON local; nada sale de tu máquina.

## Pruebas

```bash
make check
```

Las pruebas cubren los cálculos centrales, la validación, el determinismo del gráfico, la página trilingüe (mismas claves i18n en EN/PT/ES) y los tres READMEs.

## Privacidad

Local-first: solo escucha en 127.0.0.1, cero dependencias, sin CDN, sin telemetría, sin red externa.

## Límites honestos

Guía culinaria solamente: la miel es un alimento, no una medicina, y aquí no se hace ninguna afirmación medicinal o de salud. Nunca des miel a bebés menores de 1 año (riesgo de botulismo infantil). La cristalización es natural y no significa deterioro; reliquifica con suavidad y evita sobrecalentar.

## Licencia

MIT © 2026 allyxzs. Parte de la familia ARA (19xx — Comida, Sabor y Orígenes).
