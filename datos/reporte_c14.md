# Reporte dry-run c14

Período: 27/11 15:44 → 28/11 21:25 (hora AR), 29.7 hs.
Consultas: 3450 (100% sin errores).

**Veredicto: ❌ NO PASA**

| Condición | Cumple | Valor |
|---|---|---|
| P&L neto simulado ≥ US$2.0/día | no | US$1.67/día |
| ≥ 30% de los cruces en cada dirección | no | lado menor 0% |
| ≤ 50% del edge en exchanges sin API | no | 95% |
| Al menos 48 hs de datos | no | 29.7 hs |

- Oportunidades vistas (neto > 0 en algún momento): 469
- Que cuentan (duraron lo mínimo, con neto mínimo y con API): 6
- P&L neto simulado total: US$2.07
- Mediana por operación: US$0.345
- Duración mediana de las que cuentan: 600 s

## P&L por día (AR)

| Día | US$ |
|---|---|
| 2026-11-27 | 1.02 |
| 2026-11-28 | 1.05 |

## Top grupos

| Grupo | US$ |
|---|---|
| binance-ripioexchange | 1.74 |
| binance-bitso | 0.33 |

## Direcciones

- ripioexchange->binance: 5
- bitso->binance: 1

_Dry-run en modo lectura: no se operó. Un PASA habilita a pensar en plata real con tickets chicos, no la garantiza._

(guardado en /home/runner/work/quant-sports-es/quant-sports-es/repo/laboratorio/bots_v2/datos/reporte_c14.md)
