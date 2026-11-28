"""Agrega los registros oficiales por sede, radio y año. No publica microdatos.
Uso: python preparar_datos.py hurto_a_persona.csv "CODIGO DE TI.txt"
Dependencias: pandas y numpy.
"""
import argparse, json
from pathlib import Path
import numpy as np
import pandas as pd

CAMPUS = {1:"UNAL – El Volador", 2:"Universidad de Antioquia", 3:"UPB",
          4:"EAFIT", 11021:"UNAL – Robledo (Facultad de Minas)"}
ROBLEDO = {"objectid":11021,"institucion":"Universidad Nacional de Colombia – Facultad de Minas","latitud":6.2740505,"longitud":-75.5925706,"direccion":"Carrera 80 # 65-223","nombre_barrio":"Facultad de Minas","nombre_comuna":"Robledo","fuente":"https://minas.medellin.unal.edu.co/","referencia":"https://maps.app.goo.gl/uoNWF5aXhcRDcxSy5"}
YEARS = list(range(2017, 2023))
RADII = [250, 500, 1000]

def distance(lat, lon, x, y):
    lat, lon, x, y = map(np.radians, [lat, lon, x, y])
    h = np.sin((lat-x)/2)**2 + np.cos(x)*np.cos(lat)*np.sin((lon-y)/2)**2
    return 6371000 * 2 * np.arcsin(np.sqrt(np.clip(h, 0, 1)))

def protected(n):
    return None if 0 < int(n) < 5 else int(n)

def main():
    parser=argparse.ArgumentParser()
    parser.add_argument("hurtos")
    parser.add_argument("sedes")
    parser.add_argument("--salida", default="datos_agregados.json")
    args=parser.parse_args()
    raw=pd.read_csv(args.hurtos, low_memory=False)
    with open(args.sedes, encoding="utf-8-sig") as file:
        sites=[f["attributes"] for f in json.load(file)["features"]]
    sites.append(ROBLEDO)
    dates=pd.to_datetime(raw.fecha_hecho.str[:19], format="%Y-%m-%dT%H:%M:%S", errors="coerce")
    lat=pd.to_numeric(raw.latitud, errors="coerce")
    lon=pd.to_numeric(raw.longitud, errors="coerce")
    present=lat.notna() & lon.notna()
    # Caja amplia de plausibilidad; no equivale al límite municipal oficial.
    geo=lat.between(6.0,6.5) & lon.between(-76,-75.3)
    period=dates.dt.year.isin(YEARS)
    duplicate=raw.duplicated()
    # Sin identificador de hecho no se puede concluir que filas idénticas
    # sean el mismo delito. Se conservan y se reporta sensibilidad.
    coverage=[]
    for year in sorted(dates.dt.year.dropna().unique()):
        y=dates.dt.year.eq(year)
        coverage.append({"anio":int(year),"registros":int(y.sum()),
                         "con_coordenadas":int((y&present).sum()),
                         "coordenadas_plausibles":int((y&geo).sum())})
    result={"periodo":{"desde":2017,"hasta":2022},
            "fuente_hurtos":"https://medata.app.medellin.gov.co/node/16764",
            "fuente_sedes":"https://www.medellin.gov.co/servidormapas/rest/services/educacion/VC_Sedes_Instituciones/MapServer/1",
            "ultimo_hecho_en_archivo":str(dates.max()),
            "registros_originales":len(raw),"sin_coordenadas":int((~present).sum()),
            "fuera_caja_plausible":int((present&~geo).sum()),
            "filas_identicas_adicionales":int(duplicate.sum()),
            "registros_periodo":int(period.sum()),
            "registros_periodo_plausibles":int((period&geo).sum()),
            "cobertura_anual":coverage,"sedes":[]}
    for site in sites:
        sid=site["objectid"]
        if sid not in CAMPUS: continue
        dist=distance(lat,lon,site["latitud"],site["longitud"])
        item={"id":sid,"nombre":CAMPUS[sid],"nombre_fuente":site["institucion"],
              "latitud":site["latitud"],"longitud":site["longitud"],
              "direccion":site["direccion"],"barrio":site["nombre_barrio"],
              "comuna":site["nombre_comuna"],"fuente":site.get("fuente",result["fuente_sedes"]),"series":[]}
        for radius in RADII:
            for year in YEARS:
                mask=geo & dates.dt.year.eq(year) & (dist<=radius)
                n=int(mask.sum())
                nd=int((mask&~duplicate).sum())
                # Suprimir ambos si una de las dos cifras es pequeña.
                if protected(n) is None or protected(nd) is None:
                    n=nd=None
                item["series"].append({"radio_m":radius,"anio":year,
                                      "registros":n,"sin_filas_identicas":nd})
        result["sedes"].append(item)
    result["sedes"].sort(key=lambda s: list(CAMPUS).index(s["id"]) if s["id"] != 11021 else 0.5)
    Path(args.salida).write_text(json.dumps(result, ensure_ascii=False, indent=2),encoding="utf-8")

if __name__=="__main__":
    main()
