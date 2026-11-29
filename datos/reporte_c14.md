# Reporte dry-run c14

Período: 27/11 15:44 → 29/11 09:09 (hora AR), 41.4 hs.
Consultas: 4830 (100% sin errores).

**Veredicto: ❌ NO PASA**

| Condición | Cumple | Valor |
|---|---|---|
| P&L neto simulado ≥ US$2.0/día | no | US$1.40/día |
| ≥ 30% de los cruces en cada dirección | no | lado menor 0% |
| ≤ 50% del edge en exchanges sin API | no | 96% |
| Al menos 48 hs de datos | no | 41.4 hs |

- Oportunidades vistas (neto > 0 en algún momento): 544
- Que cuentan (duraron lo mínimo, con neto mínimo y con API): 7
- P&L neto simulado total: US$2.42
- Mediana por operación: US$0.347
- Duración mediana de las que cuentan: 750 s

## P&L por día (AR)

| Día | US$ |
|---|---|
| 2026-11-27 | 1.02 |
| 2026-11-28 | 1.40 |

## Top grupos

| Grupo | US$ |
|---|---|
| binance-ripioexchange | 2.09 |
| binance-bitso | 0.33 |

## Direcciones

- ripioexchange->binance: 6
- bitso->binance: 1

_Dry-run en modo lectura: no se operó. Un PASA habilita a pensar en plata real con tickets chicos, no la garantiza._

(guardado en /home/runner/work/quant-sports-es/quant-sports-es/repo/laboratorio/bots_v2/datos/reporte_c14.md)
