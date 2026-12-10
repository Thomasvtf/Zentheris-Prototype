"""Caso RD-01 del registro de pruebas (09_pruebas/): primera llamada con el servidor dormido.
Meta: la primera respuesta llega antes de 15 s, el tiempo de espera de la app.

No usa claves, no lee el .env y no escribe nada en la base: solo llama a la ruta pública de salud.
Se corre desde la carpeta api/ del repositorio (ahí está httpx):
    uv run python <ruta-de-este-archivo>               (3 ciclos, unos 65 minutos)
    uv run python <ruta-de-este-archivo> --ciclos 1    (un ciclo, unos 22 minutos)

En cada ciclo:
  1. espera 20 minutos sin llamar al servidor, para que Render (plan gratuito) se duerma,
  2. llama a la ruta de salud y mide cuánto tarda (la primera llamada, con el servidor dormido),
  3. llama otra vez enseguida y mide (con el servidor ya despierto).

Mientras corre, nadie debe usar el servidor publicado: lo despertaría y la medición no valdría.
Si la primera llamada tarda menos de 3 s, se anota como «no estaba dormido» y no cuenta.
Guarda el resultado en 09_pruebas/evidencias/RD-01/<AAAA-MM-DD>_resultado.txt.
"""

import argparse
import sys
import time
from datetime import datetime
from pathlib import Path
from zoneinfo import ZoneInfo

import httpx

SALUD = "https://zentheris-api.onrender.com/api/v1/salud"
LIMITE_APP_S = 15.0
DORMIDO_MIN_S = 3.0
ESPERA_MIN = 20
TIEMPO_MAX_S = 120.0
BOGOTA = ZoneInfo("America/Bogota")
EVIDENCIAS = Path(__file__).resolve().parent.parent / "evidencias" / "RD-01"


def ahora() -> datetime:
    return datetime.now(BOGOTA)


def llamar(c: httpx.Client) -> tuple[float, str]:
    """Devuelve (segundos, resultado). El resultado es «200» o la razón del fallo."""
    inicio = time.perf_counter()
    try:
        r = c.get(SALUD)
        return time.perf_counter() - inicio, str(r.status_code)
    except httpx.TimeoutException:
        return time.perf_counter() - inicio, f"sin respuesta en {TIEMPO_MAX_S:.0f} s"
    except httpx.HTTPError as e:
        return time.perf_counter() - inicio, type(e).__name__


def main() -> int:
    parser = argparse.ArgumentParser(description="RD-01: primera llamada con el servidor dormido")
    parser.add_argument("--ciclos", type=int, default=3)
    parser.add_argument("--espera", type=int, default=ESPERA_MIN, help="minutos sin llamar antes de cada ciclo")
    args = parser.parse_args()

    lineas = [f"Medición RD-01 · {ahora():%d/%m/%Y %H:%M} · {args.ciclos} ciclo(s), {args.espera} min de espera"]
    primeras_validas: list[float] = []
    fallos = 0

    with httpx.Client(timeout=TIEMPO_MAX_S) as c:
        for n in range(1, args.ciclos + 1):
            fin = time.time() + args.espera * 60
            print(f"Ciclo {n} de {args.ciclos}: espero {args.espera} min sin llamar "
                  f"(hasta las {datetime.fromtimestamp(fin, BOGOTA):%H:%M})...", flush=True)
            time.sleep(args.espera * 60)

            hora = ahora()
            t1, r1 = llamar(c)
            t2, r2 = llamar(c)
            if r1 != "200":
                nota = "FALLA: la primera llamada no respondió bien"
                fallos += 1
            elif t1 < DORMIDO_MIN_S:
                nota = "no estaba dormido (no cuenta)"
            else:
                primeras_validas.append(t1)
                nota = "dentro del límite de la app" if t1 < LIMITE_APP_S else "SUPERA el límite de 15 s de la app"
            linea = (f"Ciclo {n} · {hora:%H:%M} · primera {t1:.1f} s ({r1}) · "
                     f"segunda {t2:.2f} s ({r2}) · {nota}")
            print(linea, flush=True)
            lineas.append(linea)

    if fallos:
        resultado = "RESULTADO: NO PASA (hubo llamadas sin respuesta correcta)"
    elif not primeras_validas:
        resultado = "RESULTADO: INCOMPLETO (el servidor nunca estuvo dormido; repetir sin usarlo)"
    elif max(primeras_validas) < LIMITE_APP_S:
        resultado = f"RESULTADO: PASA (peor primera llamada {max(primeras_validas):.1f} s, límite 15 s)"
    else:
        resultado = f"RESULTADO: NO PASA (peor primera llamada {max(primeras_validas):.1f} s, límite 15 s)"
    lineas.append(resultado)

    EVIDENCIAS.mkdir(parents=True, exist_ok=True)
    archivo = EVIDENCIAS / f"{ahora():%Y-%m-%d}_resultado.txt"
    archivo.write_text("\n".join(lineas) + "\n", encoding="utf-8")
    print("\n" + resultado)
    print(f"Guardado en {archivo}")
    return 0 if resultado.startswith("RESULTADO: PASA") else 1


if __name__ == "__main__":
    sys.exit(main())
