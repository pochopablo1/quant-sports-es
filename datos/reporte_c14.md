# Reporte dry-run c14

Período: 27/11 15:44 → 30/11 08:45 (hora AR), 65.0 hs.
Consultas: 7590 (100% sin errores).

**Veredicto: ❌ NO PASA**

| Condición | Cumple | Valor |
|---|---|---|
| P&L neto simulado ≥ US$2.0/día | sí | US$2.31/día |
| ≥ 30% de los cruces en cada dirección | no | lado menor 0% |
| ≤ 50% del edge en exchanges sin API | no | 98% |

- Oportunidades vistas (neto > 0 en algún momento): 816
- Que cuentan (duraron lo mínimo, con neto mínimo y con API): 17
- P&L neto simulado total: US$6.25
- Mediana por operación: US$0.351
- Duración mediana de las que cuentan: 810 s

## P&L por día (AR)

| Día | US$ |
|---|---|
| 2026-11-27 | 1.02 |
| 2026-11-28 | 1.40 |
| 2026-11-29 | 3.83 |

## Top grupos

| Grupo | US$ |
|---|---|
| binance-ripioexchange | 4.15 |
| binance-bitso | 2.10 |

## Direcciones

- ripioexchange->binance: 11
- bitso->binance: 6

_Dry-run en modo lectura: no se operó. Un PASA habilita a pensar en plata real con tickets chicos, no la garantiza._

(guardado en /home/runner/work/quant-sports-es/quant-sports-es/repo/laboratorio/bots_v2/datos/reporte_c14.md)
