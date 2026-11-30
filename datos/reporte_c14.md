# Reporte dry-run c14

Período: 27/11 15:44 → 30/11 20:29 (hora AR), 76.8 hs.
Consultas: 8970 (100% sin errores).

**Veredicto: ❌ NO PASA**

| Condición | Cumple | Valor |
|---|---|---|
| P&L neto simulado ≥ US$2.0/día | sí | US$2.41/día |
| ≥ 30% de los cruces en cada dirección | no | lado menor 0% |
| ≤ 50% del edge en exchanges sin API | no | 98% |

- Oportunidades vistas (neto > 0 en algún momento): 1000
- Que cuentan (duraron lo mínimo, con neto mínimo y con API): 20
- P&L neto simulado total: US$7.71
- Mediana por operación: US$0.362
- Duración mediana de las que cuentan: 690 s

## P&L por día (AR)

| Día | US$ |
|---|---|
| 2026-11-27 | 1.02 |
| 2026-11-28 | 1.40 |
| 2026-11-29 | 3.83 |
| 2026-11-30 | 1.46 |

## Top grupos

| Grupo | US$ |
|---|---|
| binance-ripioexchange | 5.61 |
| binance-bitso | 2.10 |

## Direcciones

- ripioexchange->binance: 14
- bitso->binance: 6

_Dry-run en modo lectura: no se operó. Un PASA habilita a pensar en plata real con tickets chicos, no la garantiza._

(guardado en /home/runner/work/quant-sports-es/quant-sports-es/repo/laboratorio/bots_v2/datos/reporte_c14.md)
