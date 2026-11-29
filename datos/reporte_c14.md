# Reporte dry-run c14

Período: 27/11 15:44 → 29/11 14:59 (hora AR), 47.2 hs.
Consultas: 5520 (100% sin errores).

**Veredicto: ❌ NO PASA**

| Condición | Cumple | Valor |
|---|---|---|
| P&L neto simulado ≥ US$2.0/día | no | US$1.87/día |
| ≥ 30% de los cruces en cada dirección | no | lado menor 0% |
| ≤ 50% del edge en exchanges sin API | no | 95% |
| Al menos 48 hs de datos | no | 47.2 hs |

- Oportunidades vistas (neto > 0 en algún momento): 638
- Que cuentan (duraron lo mínimo, con neto mínimo y con API): 10
- P&L neto simulado total: US$3.68
- Mediana por operación: US$0.353
- Duración mediana de las que cuentan: 1200 s

## P&L por día (AR)

| Día | US$ |
|---|---|
| 2026-11-27 | 1.02 |
| 2026-11-28 | 1.40 |
| 2026-11-29 | 1.27 |

## Top grupos

| Grupo | US$ |
|---|---|
| binance-ripioexchange | 2.95 |
| binance-bitso | 0.73 |

## Direcciones

- ripioexchange->binance: 8
- bitso->binance: 2

_Dry-run en modo lectura: no se operó. Un PASA habilita a pensar en plata real con tickets chicos, no la garantiza._

(guardado en /home/runner/work/quant-sports-es/quant-sports-es/repo/laboratorio/bots_v2/datos/reporte_c14.md)
