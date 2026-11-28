# Procedimiento del Final Project

## 1. Alcance y preparación

El enunciado de Final Project define las reglas, las rutas de entrega y las comprobaciones de evaluación. Del Módulo 4 apliqué la preparación con Conda y VS Code de la parte 1, el flujo de Git de la parte 2, la estructura y la instalación editable de la parte 3, y las ramas y pull requests de la parte 4. El paso 24 sirvió de referencia para numerar las celdas y empezar las clases. El ejemplo de notebook del paso 22 sirvió de referencia para organizar la lectura, la limpieza, la agregación y la gráfica.

El repositorio se inicializó en `C:\Users\fferr\codex-vscode\final-project`. Se crearon `data/`, `notebooks/`, `reports/` y el paquete `src/final_project/`. Git conserva `data/.gitkeep`. El patrón `data/*` de `.gitignore` mantiene las descargas locales fuera del historial.

```powershell
New-Item -ItemType Directory -Path final-project
git -C final-project init -b main
Set-Location final-project
git add .gitignore data/.gitkeep reports/.gitkeep environment.yml pyproject.toml README.md src/final_project/__init__.py
git commit -m "chore: initialize reproducible project"
```

Miniforge ya estaba instalado. Se creó un entorno específico con Python 3.13, pandas 2.2 y Matplotlib 3.10, además de `pip`, `setuptools`, OpenBLAS e `ipykernel`. La instalación local usó la caché de Conda para crear el entorno y el comando estándar de instalación editable para compilar el paquete. Las versiones comprobadas fueron Python 3.13.18, pandas 2.2.3 y Matplotlib 3.10.9.

```powershell
$conda = "$env:USERPROFILE\miniforge3\Scripts\conda.exe"
& $conda --version
& $conda env list
& $conda env create --offline -f environment.yml
& $conda run -n final_project python -m pip install -e .
& $conda run -n final_project python main.py
```

La secuencia de evaluación con Conda en el PATH está en el [README](README.md). Para ejecutar el notebook en VS Code, se selecciona el kernel `final_project`.

## 2. Parte 1 · Simulación

1. **Alojamiento.** `Place` convierte el ID en coordenadas, determina los vecinos válidos y los cuatro cuadrantes y sortea una tarifa entera dentro del intervalo de su zona. Registra el precio inicial como 900 veces la tarifa. En cada mes compara esa tarifa con la media de su zona. La ocupación se sortea entre 5 y 15 días para las tarifas superiores a la media y entre 10 y 20 para las demás.
2. **Anfitrión.** `Host` conserva su zona de origen, su saldo y el conjunto de sus propiedades. Suma los ingresos del mes. Genera una puja por cada propiedad vecina y asequible. El precio solicitado es el de la transacción más reciente, incluido el valor de inicio si aún no se ha vendido.
3. **Mercado.** `City` primero configura los 100 alojamientos y después asigna un anfitrión inicial a cada uno. Al cierre del mes recoge las pujas, las ordena en pandas por excedente disponible descendente y usa un orden estable en caso de empate. Aprueba como máximo una compra por anfitrión y una venta por propiedad. Al ejecutar cada venta actualiza los saldos, la propiedad y el historial del precio.
4. **Ejecución.** `main.py` simula 180 meses por escenario con la semilla 42. Se crea una ciudad nueva en cada versión, por lo que ambas comparten los sorteos de tarifas y ocupación. La riqueza de cada anfitrión suma su saldo y el último precio registrado de sus propiedades.
5. **Regla modificada.** En v0, la puja es el saldo disponible. En v1, la puja paga el precio solicitado más el 50 % del excedente. La prioridad de las pujas se sigue calculando con el excedente original. La hipótesis era que conservar liquidez permitiría a más anfitriones seguir pujando y podría reducir la concentración.

| Resultado al mes 180 | Regla original v0 | Regla modificada v1 |
| --- | ---: | ---: |
| Compraventas acumuladas | 433 | 673 |
| Cuota de alojamientos de los diez mayores anfitriones | 26 % | 34 % |

Los diez mayores anfitriones empezaron con el 10 % del total. En esta ejecución, la variante aumentó la cuota final en 8 puntos porcentuales y generó 240 ventas adicionales. En v0, la riqueza mínima fue 62.774, la mediana fue 1.564.998 y la máxima fue 33.863.587 unidades monetarias, redondeadas a la unidad.

- [graph1.png](reports/graph1.png) contiene las 100 barras de riqueza final v0, ordenadas de menor a mayor y coloreadas por zona de origen.
- [graph2_v0.png](reports/graph2_v0.png) y [graph2_v1.png](reports/graph2_v1.png) muestran la concentración mensual en dos gráficas con los mismos ejes.

La comprobación del modelo se ejecutó con Python en ambas versiones durante los 180 meses. Verificó los vecinos de esquina, borde e interior, el orden de los cuadrantes, un mes sin pujas y las pujas incompatibles por comprador o propiedad. En cada mes verificó que cada alojamiento tuviera un único dueño, que el historial registrara el precio pagado, que los saldos fueran no negativos y que el saldo agregado solo aumentara por los ingresos de las estancias.

```powershell
& $conda run -n final_project python main.py
Get-FileHash reports/graph1.png,reports/graph2_v0.png,reports/graph2_v1.png
& $conda run -n final_project python main.py
Get-FileHash reports/graph1.png,reports/graph2_v0.png,reports/graph2_v1.png
```

Los tres SHA-256 coincidieron entre ejecuciones.

## 3. Parte 2 · Análisis de Barcelona

Descargué dos publicaciones de la misma ciudad desde Inside Airbnb. La de septiembre cumple la condición de los últimos 12 meses en la fecha del trabajo. Usé los archivos detallados y comprobé que ambas publicaciones incluyeran las cuatro variables de interés. La fecha identifica cada publicación. El día de captura de cada fila puede variar dentro de ella.

```powershell
curl.exe --fail --silent --show-error --location --output data/barcelona-2026-06-24.csv.gz https://data.insideairbnb.com/spain/catalonia/barcelona/2026-06-24/data/listings.csv.gz
curl.exe --fail --silent --show-error --location --output data/barcelona-2026-09-17.csv.gz https://data.insideairbnb.com/spain/catalonia/barcelona/2026-09-17/data/listings.csv.gz
git check-ignore data/barcelona-2026-06-24.csv.gz data/barcelona-2026-09-17.csv.gz
Get-FileHash data/*.gz
```

| Fecha | SHA-256 |
| --- | --- |
| 24-06-2026 | `aefc9848413a265973255a3ba6e43b650b645f9ee558a2474912e9c9d06a77fa` |
| 17-09-2026 | `226f5e6af36cc82286765cda452cbe9abd6fbd70415aaf2b23a07805f6fbf23e` |

1. El notebook lee `id`, `host_id`, `room_type` y `neighbourhood_cleansed`. Limpia espacios y valores en blanco y verifica registros incompletos y duplicados por ID. Los dos archivos tienen cero incompletos y cero duplicados en las variables usadas.
2. Conserva los anuncios de vivienda entera y, para cada publicación, cuenta cuántas viviendas enteras anuncia cada anfitrión en toda Barcelona. Clasifica como anfitrión con varios anuncios a quien tiene al menos dos.
3. Calcula la proporción de viviendas enteras anunciadas por esos anfitriones en cada barrio. Selecciona ocho barrios según el menor recuento de cada barrio entre las dos publicaciones. En todos los grupos mostrados hay al menos 535 anuncios.
4. Guarda [graph3.png](reports/graph3.png), con los dos porcentajes por barrio, y muestra en el notebook los tamaños de muestra y las diferencias en puntos porcentuales.

| Resultado | 24 de junio | 17 de septiembre |
| --- | ---: | ---: |
| Anuncios de cualquier tipo | 15.293 | 15.236 |
| Anuncios de vivienda entera | 10.844 | 10.602 |
| Proporción de viviendas enteras anunciadas por anfitriones con varios anuncios en Barcelona | 82,8 % | 82,4 % |
| Proporción en el Raval | 73,9 % | 76,4 % |
| Proporción en la Dreta de l’Eixample | 90,3 % | 89,3 % |

El Raval registró el mayor cambio en valor absoluto de los ocho barrios, +2,5 puntos porcentuales. En septiembre, la diferencia entre el Raval y la Dreta de l’Eixample fue de 12,9 puntos. Las diferencias entre barrios fueron mayores que los cambios observados entre publicaciones. Los datos identifican cuentas de anfitriones y anuncios publicados. [Inside Airbnb, catálogo de datos](https://insideairbnb.com/get-the-data/)

## 4. Presentación y verificación

Se generó [`reports/presentation.pdf`](reports/presentation.pdf) con `matplotlib.backends.backend_pdf.PdfPages`, en formato 16:9. La primera diapositiva interpreta `graph2_v0.png`. La segunda incluye los dos fragmentos de código, la hipótesis y la comparación con v1. La tercera muestra `graph3.png`, los tamaños de muestra y el resultado de Barcelona. Se comprobaron las tres páginas mediante extracción de texto y revisión visual de las vistas previas.

Los comandos de ejecución automatizada y verificación de la presentación fueron los siguientes. El código de los dos auxiliares temporales está al final de este informe.

```powershell
$python = "$env:USERPROFILE\miniforge3\envs\final_project\python.exe"
$env:JUPYTER_RUNTIME_DIR = Join-Path $env:TEMP 'final-project-jupyter'
$env:IPYTHONDIR = Join-Path $env:TEMP 'final-project-ipython'
$env:MPLCONFIGDIR = Join-Path $env:TEMP 'final-project-mpl'
$env:PYTHONIOENCODING = 'utf-8'
& $python (Join-Path $env:TEMP 'final-project-execute-notebook.py')
$env:FINAL_PROJECT_PDF_PREVIEW = $env:TEMP
& $python (Join-Path $env:TEMP 'final-project-presentation.py')
& 'C:\Program Files\Git\ucrt64\bin\pdftotext.exe' -layout -enc UTF-8 reports/presentation.pdf -
```

### Prueba desde un clon limpio

Se creó un clon temporal y se integró en él la revisión de `part2` que ya contenía la presentación y el README. Se copiaron los CSV ignorados por Git. Para comprobar que la instalación editable apuntaba al código del clon, se usó un entorno virtual temporal que reutilizaba las dependencias del entorno Conda recién creado. La ruta de importación de `final_project` quedó dentro de `src/` en el clon.

```powershell
$checkRoot = Join-Path $env:TEMP ('final-project-rebuild-' + [guid]::NewGuid().ToString('N').Substring(0,8))
$clone = Join-Path $checkRoot 'project'
$venv = Join-Path $checkRoot 'python'
git clone --no-hardlinks --branch main . $clone
git -C $clone merge --no-ff origin/part2 -m "Integrate the final presentation for clone validation"
Copy-Item data/barcelona-2026-06-24.csv.gz,data/barcelona-2026-09-17.csv.gz -Destination (Join-Path $clone 'data')
& $python -m venv --system-site-packages --without-pip $venv
$checkPython = Join-Path $venv 'Scripts\python.exe'
Push-Location $clone
& $checkPython -m pip install --no-build-isolation -e .
& $checkPython main.py
& $checkPython (Join-Path $env:TEMP 'final-project-clone-notebook.py')
git status --porcelain
Pop-Location
```

El ejecutor temporal del clon usa el mismo código de Jupyter incluido en el anexo. La comprobación confirmó que las cuatro gráficas regeneradas coinciden con las versiones de Git y que el PDF tiene tres páginas.

## 5. Ramas, commits y GitHub

Se inicializó `main` y se crearon `part1` y `part2` desde el mismo commit base. Los cambios se registraron por componente. La integración local usó `git merge --no-ff` para conservar la separación del trabajo. Los commits de la tabla corresponden al trabajo de implementación realizado en esta sesión.

| Rama | Commit | Mensaje de Git |
| --- | --- | --- |
| `main` | `dc15fcc` | `chore: initialize reproducible project` |
| `part1` | `acccdd8` | `feat(place): model location, price and demand` |
| `part1` | `d3f7b62` | `feat(host): model rental earnings and acquisition bids` |
| `part1` | `45454f4` | `feat(city): clear the market and transfer ownership` |
| `part1` | `4d17b28` | `feat(simulation): run and chart both bidding rules` |
| `part1` | `da823a5` | `docs(reports): add reproducible market charts` |
| `part2` | `476a295` | `feat(analysis): compare Barcelona host concentration across releases` |
| `part2` | `012456d` | `docs(reports): add the Barcelona comparison chart` |
| `part2` | `58a357c` | `docs(presentation): add three slides with both findings` |
| `part2` | `eccc038` | `docs(readme): record group members and dataset links` |
| `part2` | Consultar `git log -1 -- PROCEDIMIENTO.md` | `docs: record the workflow and verified results` |
| `main` local | `c498684` | `Merge branch 'part1': market simulation` |
| `main` local | `5905f01` | `Merge branch 'part2': Barcelona data analysis` |

Estos son los comandos de preparación y revisión del historial.

```shell
git switch -c part1
git add -- src/final_project/place.py
git commit -m "feat(place): model location, price and demand"
git add -- src/final_project/host.py
git commit -m "feat(host): model rental earnings and acquisition bids"
git add -- src/final_project/city.py
git commit -m "feat(city): clear the market and transfer ownership"
git add -- main.py
git commit -m "feat(simulation): run and chart both bidding rules"
git add -- reports/graph1.png reports/graph2_v0.png reports/graph2_v1.png
git commit -m "docs(reports): add reproducible market charts"
git switch main
git switch -c part2
git add -- notebooks/part2.ipynb
git commit -m "feat(analysis): compare Barcelona host concentration across releases"
git add -- reports/graph3.png
git commit -m "docs(reports): add the Barcelona comparison chart"
git switch main
git merge --no-ff part1 -m "Merge branch 'part1': market simulation"
git merge --no-ff part2 -m "Merge branch 'part2': Barcelona data analysis"
git switch part2
git add -- data/.gitkeep reports/.gitkeep reports/presentation.pdf
git commit -m "docs(presentation): add three slides with both findings"
git add -- README.md
git commit -m "docs(readme): record group members and dataset links"
git add -- PROCEDIMIENTO.md
git commit -m "docs: record the workflow and verified results"
git switch main
git merge --no-ff part2 -m "Merge branch 'part2': presentation and delivery notes"
git log --graph --oneline --decorate --all
git status --short --branch
```

Se añadió el remoto autorizado y se subió la base común a `main` para que ambas ramas se pudieran revisar como cambios independientes. En la ejecución con otra cuenta de Windows, Git requirió `-c safe.directory=C:/Users/fferr/codex-vscode/final-project` para confiar en este directorio durante los comandos de subida. Esa opción se aplicó por comando.

```shell
git remote add origin https://github.com/upf-ff/final-project.git
git push origin dc15fcc:refs/heads/main part1:refs/heads/part1
git push origin part2:refs/heads/part2
```

Se ejecutó un `POST` a `https://api.github.com/repos/upf-ff/final-project/pulls` por cada PR, con `base=main` y `head=part1` o `head=part2`. PowerShell usó `Invoke-RestMethod` y la sesión existente de Git Credential Manager. Las credenciales se usaron en memoria.

- [PR #1 · Simulación](https://github.com/upf-ff/final-project/pull/1)
- [PR #2 · Análisis y presentación](https://github.com/upf-ff/final-project/pull/2)

Ambos PR se abrieron para revisión. La copia local de `main` reúne los entregables. En GitHub, los cambios están en las ramas de sus respectivos PR y llegarán a `main` al fusionarlos. La revisión de los compañeros, sus contribuciones individuales y la entrega en Aula Global corresponden al grupo.

## Anexo · Código usado para verificar el notebook y generar la presentación

<details>
<summary>Código del ejecutor temporal de Jupyter</summary>

```python
import json
import sys
from pathlib import Path

from jupyter_client import KernelManager


def show_output(message):
    if message["msg_type"] == "stream":
        print(message["content"]["text"], end="")
    elif message["msg_type"] in {"display_data", "execute_result"}:
        data = message["content"]["data"]
        if "image/png" not in data and "text/plain" in data:
            print(data["text/plain"])


root = Path.cwd()
notebook_path = root / "notebooks" / "part2.ipynb"
notebook = json.loads(notebook_path.read_text(encoding="utf-8"))
manager = KernelManager(kernel_name="python3")
manager.kernel_spec.argv[0] = sys.executable
manager.start_kernel(cwd=str(notebook_path.parent))
client = manager.client()
client.start_channels()
try:
    client.wait_for_ready(timeout=30)
    for number, cell in enumerate(notebook["cells"], start=1):
        if cell["cell_type"] != "code":
            continue
        content = client.execute_interactive(
            "".join(cell["source"]), timeout=60, output_hook=show_output
        )["content"]
        if content["status"] != "ok":
            raise RuntimeError(f"Cell {number}: " + "\n".join(content["traceback"]))
    print("Notebook executed successfully in an IPython kernel.")
finally:
    client.stop_channels()
    manager.shutdown_kernel(now=True)
```

</details>

<details>
<summary>Código usado para generar el PDF</summary>

```python
from os import environ
from pathlib import Path

import matplotlib

matplotlib.use("Agg")

import matplotlib.pyplot as plt
from matplotlib.backends.backend_pdf import PdfPages

REPORTS = Path("reports")
NAVY, INK, MUTED = "#17273f", "#1f324c", "#435872"
plt.rcParams["pdf.fonttype"] = 42

BLUE, TEAL = "#3859a3", "#147d75"
PANEL, RULE = "#eef3f8", "#dbe4ee"


def slide(title, subtitle):
    fig = plt.figure(figsize=(13.333, 7.5), facecolor="white")
    fig.text(0.045, 0.91, title, color=NAVY, fontsize=26, weight="bold")
    fig.text(0.046, 0.855, subtitle, color=MUTED, fontsize=13)
    return fig


def chart(fig, filename, box):
    ax = fig.add_axes(box)
    ax.imshow(plt.imread(REPORTS / filename), interpolation="antialiased")
    ax.set_axis_off()


def panel(fig, box, color=PANEL):
    ax = fig.add_axes(box, facecolor=color)
    ax.set_xticks([])
    ax.set_yticks([])
    for spine in ax.spines.values():
        spine.set_visible(False)
    return ax


def save(pdf, fig, footer):
    fig.add_artist(plt.Line2D([0.046, 0.955], [0.094, 0.094],
                              transform=fig.transFigure, color=RULE, linewidth=1))
    fig.text(0.046, 0.055, footer, color=MUTED, fontsize=10)
    pdf.savefig(fig)
    if preview_dir := environ.get("FINAL_PROJECT_PDF_PREVIEW"):
        preview = Path(preview_dir) / f"final-project-slide-{pdf.get_pagecount()}.png"
        fig.savefig(preview, dpi=85)
    plt.close(fig)


with PdfPages(REPORTS / "presentation.pdf", metadata={
    "Title": "Final Project | Airbnb market and host concentration",
    "Subject": "Programming I · Final Project",
    "CreationDate": None,
    "ModDate": None,
}) as pdf:
    fig = slide("The ten largest hosts end up with 26 of 100 listings",
                "Original rule | A buyer offers their entire available balance")
    chart(fig, "graph2_v0.png", [0.04, 0.14, 0.69, 0.64])
    card = panel(fig, [0.744, 0.215, 0.213, 0.51])
    card.text(0.09, 0.83, "10% → 26%", color=BLUE, fontsize=29, weight="bold")
    card.text(0.09, 0.72, "Top-ten share, months 0–180", color=INK, fontsize=10.5)
    card.text(0.09, 0.52, "433", color=NAVY, fontsize=25, weight="bold")
    card.text(0.09, 0.42, "Sales over 15 years", color=INK, fontsize=11)
    card.text(0.09, 0.17, "Hosts can buy only properties\nadjacent to their portfolios.",
              color=MUTED, fontsize=10.5, linespacing=1.35)
    save(pdf, fig, "Simulation · 100 listings · Monthly steps · Random seed 42")

    fig = slide("Buyers kept cash and concentration rose in this run",
                "Rule experiment | The asking price and the affordability test stay the same")
    code = panel(fig, [0.046, 0.40, 0.49, 0.365], color=NAVY)
    code.text(0.05, 0.80, "Original rule (v0)", color="#a9c3ff", fontsize=12, weight="bold")
    code.text(0.05, 0.61, "bid_price = self.profits", color="white",
              fontsize=12.5, family="monospace")
    code.text(0.05, 0.38, "Modified rule (v1)", color="#83e2d3", fontsize=12, weight="bold")
    code.text(0.05, 0.15, "spread = self.profits - ask_price\nbid_price = ask_price + 0.5 * spread",
              color="white", fontsize=12.5, family="monospace", linespacing=1.45)
    chart(fig, "graph2_v1.png", [0.557, 0.305, 0.399, 0.475])
    fig.text(0.048, 0.317, "Hypothesis", color=BLUE, fontsize=13, weight="bold")
    fig.text(0.048, 0.235, "Buyers keeping cash could help more hosts keep bidding\nand lower concentration.",
             color=INK, fontsize=11.5, linespacing=1.4)
    fig.text(0.565, 0.265, "Observed with the same seed", color=TEAL, fontsize=13, weight="bold")
    fig.text(0.565, 0.185, "Top-ten share: 26% → 34%\nCompleted sales: 433 → 673",
             color=INK, fontsize=12, linespacing=1.4)
    save(pdf, fig, "Bid priority uses the available surplus in both versions. The result describes this seeded run.")

    fig = slide("Host concentration stayed high in Barcelona",
                "Inside Airbnb | Entire-home listings, June and September 2026")
    chart(fig, "graph3.png", [0.028, 0.145, 0.707, 0.635])
    card = panel(fig, [0.744, 0.202, 0.213, 0.554])
    card.text(0.085, 0.84, "82.8% → 82.4%", color=BLUE, fontsize=22, weight="bold")
    card.text(0.085, 0.73, "Citywide, June to September", color=INK, fontsize=10.5)
    card.text(0.085, 0.56, "+2.5 pp", color=TEAL, fontsize=21, weight="bold")
    card.text(0.085, 0.45, "El Raval, the largest change\namong the eight displayed",
              color=INK, fontsize=10, linespacing=1.35)
    card.text(0.085, 0.16, "10,844 homes in June\n10,602 in September",
              color=MUTED, fontsize=10.5, linespacing=1.4)
    save(pdf, fig, "Source: Inside Airbnb · Barcelona detailed listings · 24 Jun and 17 Sep 2026 · CC BY 4.0")
```

</details>
