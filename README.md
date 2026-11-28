# Final Project · Programming I

Universitat Pompeu Fabra · Simulación de un mercado de alojamientos y análisis de concentración en Barcelona.

## Integrantes

- Francesc Ferrer ([upf-ff](https://github.com/upf-ff))
- Guillem Puig ([guillempuiig](https://github.com/guillempuiig))
- Ibai Sosa ([Ibaiupf1498](https://github.com/Ibaiupf1498))
- Gerard Peñaranda ([GerardPA](https://github.com/GerardPA))

## Parte 1 · Simulación

Ejecuta estos comandos desde la raíz del repositorio.

```shell
conda env create -f environment.yml
conda activate final_project
pip install -e .
python main.py
```

El programa utiliza la semilla 42 y simula 180 meses en una cuadrícula de 10 × 10. Genera [graph1.png](reports/graph1.png) con la riqueza final individual y [graph2_v0.png](reports/graph2_v0.png) y [graph2_v1.png](reports/graph2_v1.png) con la concentración de alojamientos en ambas versiones. Los diez anfitriones con más propiedades terminan con el 26 % de los alojamientos en la versión original y con el 34 % en la variante, que les permite retener parte del saldo en cada compra.

## Parte 2 · Inside Airbnb

Descarga ambos archivos y guárdalos comprimidos en `data/` con los nombres de la tabla.

| Publicación de Barcelona | Nombre local | CSV detallado |
| --- | --- | --- |
| 24 de junio de 2026 | `barcelona-2026-06-24.csv.gz` | [Descargar CSV de junio](https://data.insideairbnb.com/spain/catalonia/barcelona/2026-06-24/data/listings.csv.gz) |
| 17 de septiembre de 2026 | `barcelona-2026-09-17.csv.gz` | [Descargar CSV de septiembre](https://data.insideairbnb.com/spain/catalonia/barcelona/2026-09-17/data/listings.csv.gz) |

Estos comandos descargan los archivos desde Windows PowerShell.

```powershell
curl.exe --fail --location --output data/barcelona-2026-06-24.csv.gz https://data.insideairbnb.com/spain/catalonia/barcelona/2026-06-24/data/listings.csv.gz
curl.exe --fail --location --output data/barcelona-2026-09-17.csv.gz https://data.insideairbnb.com/spain/catalonia/barcelona/2026-09-17/data/listings.csv.gz
```

Abre [notebooks/part2.ipynb](notebooks/part2.ipynb) en VS Code, selecciona el kernel de Conda `final_project` y ejecuta todas las celdas. El notebook genera [graph3.png](reports/graph3.png). En Barcelona, la proporción de viviendas enteras anunciadas por anfitriones con al menos dos anuncios de ese tipo pasó del 82,8 % al 82,4 %. La gráfica compara ocho barrios seleccionados por volumen de anuncios. Para cada barrio se usa el menor de sus dos recuentos.

Datos de Barcelona de [Inside Airbnb](https://insideairbnb.com/get-the-data/), bajo licencia [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/).

## Entrega

- [Presentación de tres diapositivas](reports/presentation.pdf)
- [Procedimiento, comandos, commits y resultados](PROCEDIMIENTO.md)
