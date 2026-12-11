# 🏙️ Urban Land Use Evaluator (ULE)

### Version 3.09 — Integrated 3D Urban Massing, Persistent Standards Engine, Spatial Analytics & AI Planning Platform

An end-to-end computational urban planning platform integrating **2D/3D GIS Visualization**, **Statutory Per-Capita Evaluation**, **RSMG Automated Zoning**, **CA–Markov Forecasting**, **Road-Network Accessibility**, **In-Browser Python (Pyodide)**, and a **Context-Aware AI Planning Agent**.

---

## 📖 Overview

**Urban Land Use Evaluator (ULE)** is a browser-based spatial decision-support system built for urban planners, GIS specialists, academic researchers, and municipal consultants. It unifies quantitative land-use auditing, spatial accessibility modeling, spatio-temporal simulation, and interactive 3D urban morphology within a single zero-install client interface backed by optional Python and AI services.

With the release of **Version 3.0** and **Version 3.09**, ULE evolves from a 2D per-capita calculator into a full **3D Web-GIS and Scenario Management Environment**, introducing persistent client-side database storage, dynamic height-extruded 3D parcel modeling, real-time solar shadow simulation, and companion Python geospatial pipelines.

---

## 🚀 Evolution & What's New (v3.0 & v3.09)

### 1. 3D Urban Massing & Solar Shadow Analyzer (Three.js Extrusion Engine — v3.09)
ULE v3.09 introduces an interactive hardware-accelerated **WebGL 3D City Engine** powered by **Three.js (`r128`)** that extrudes uploaded 2D Shapefile polygons into 3D building masses directly in the browser.

* **Dynamic Height Extrusion:** Automatically extrudes parcel polygons using floor-count or height attributes (`floors`, `stories`, `height`, `ertefa`, `طبقات`, `ارتفاع`) multiplied by a configurable floor-to-floor scale factor (default: `3.2 m`), or falls back to intelligent land-use-specific height defaults.
* **Dual Thematic Rendering Modes:**
  * **Compliance Status Mode:** Colors 3D buildings by per-capita evaluation status (*Deficit / Below Minimum*, *Within Standard*, *Surplus / Above Maximum*, *Unmapped*).
  * **Standard Land-Use Mode:** Renders parcels using customizable land-use color palettes with live color pickers per category.
* **Real-Time Solar & Shadow Simulation:** Features directional sunlight with `2048 × 2048` soft shadow mapping (`PCFSoftShadowMap`) and an interactive solar elevation slider to analyze shadow casting across urban blocks.
* **Interactive Raycasting & Live Height Editing:** Clicking any 3D parcel displays an on-screen HUD with parcel ID, existing/standard land use, area, compliance status, and an inline **live height editor** to test massing scenarios in real time.

### 2. Persistent Local Database & Dynamic Standards Engine (v3.0)
Version 3.0 upgrades the static standard lookup table into a structured, persistent **Client-Side State & Standards Database** (`localStorage` + JSON import/export).

* **Editable SCUPA Table 3 Benchmarks:** Stores minimum and maximum per-capita standards ($\text{m}^2/\text{capita}$) across all four statutory population tiers (`<50k`, `50k–250k`, `250k–1M`, `>1M`) with full support for adding custom land-use categories, editing thresholds, and overriding rules per project.
* **Scenario & Project Snapshots:** Saves and restores complete project states—including raw tabular/spatial records, field mappings, custom 3D parcel height overrides (`__custom_height`), color palettes, and active parameters.
* **Smart Column & Alias Auto-Detection (`findAlias`):** Automatically maps Persian and English attribute headers across heterogeneous Shapefiles and CSVs (`land_use`, `karbari`, `area_m2`, `masahat`, `floors`, `طبقات`, etc.).

### 3. Companion Python Geospatial Pipeline & Synthetic Dataset Generator (v3.09)
To bridge desktop GIS workflows with the browser engine, v3.09 includes two standalone Python utilities:
* **Shapefile Preparation & Attribute Standardizer (`prepare_ule_shapefile.py`):** Reprojects vector layers to projected metric coordinates (UTM), repairs invalid geometries, computes exact geodesic/planar areas (`area_m2`), estimates floor counts/heights, and exports clean UTF-8 Shapefiles ready for ULE 3D ingestion.
* **Synthetic Urban Testbed Generator (`generate_sample_city.py`):** Generates realistic multi-parcel urban grid Shapefiles (`.shp`, `.dbf`, `.prj`, `.cpg`) with varied land uses, floor counts, and population metadata for benchmarking 2D/3D modules.

---

## 🧩 Core Analytical Modules (Integrated from v2.0 – v3.09)

### 1. Statutory Urban Land-Use & Per-Capita Evaluation
* Evaluates existing land-use areas against **Table 3 of the Supreme Council of Urban Planning and Architecture of Iran (SCUPA — Approved 1389/03/10)** as well as custom user-defined standards.
* Calculates existing per-capita values, required areas, net surpluses/shortages ($\text{m}^2$), and percentage compliance across population tiers, including commercial/service adjustment rules ($+0.5\text{ m}^2$).

### 2. Existing RSMG Zoning Generator & Spatial Mix-Use Detection
* **Automated 4-Zone Classification:** Categorizes parcels into **R (Residential)**, **S (Service & Activity)**, **M (Mixed-Use)**, and **G (Green & Conservation)** with sub-zone traceability (`R1/R2`, `S1–S3`, `M2`, `G1–G3`).
* **Edge-to-Edge Spatial Neighborhood Mix-Use Detector (`M-Mix`):** Uses spatial grid hashing and exact polygon segment-to-segment distance calculations (`segSegDistSq`) within a configurable proximity threshold (default: `55 m`) to reclassify functionally diverse clusters as Mixed-Use (`M`) while preserving `BASE_CODE`.
* **Zero-Dependency Binary Shapefile Exporter:** Generates and bundles valid ESRI Shapefile archives (`.shp`, `.shx`, `.dbf` UTF-8, `.prj`, `.cpg`) and `.csv` reports directly in the browser.

### 3. Spatio-Temporal Land-Use Forecasting (CA–Markov)
* **Two-Epoch Calibration ($T_0 \rightarrow T_1$):** Computes empirical Markov transition probability matrices ($P$) from historical Shapefiles or CSV tables.
* **Continuous-Time Projection ($T_2$):** Uses binary matrix exponentiation and Denman–Beavers matrix square-root iteration ($P^k$) to forecast land-use demand for any target year.
* **Cellular Automata Spatial Allocation:** Allocates projected quotas onto configurable spatial grids (`36×36`, `48×48`, `64×64`) using a `3 × 3` Moore neighborhood suitability filter and green-space conservation rules.

### 4. Offline Road-Network Accessibility & Service Buffer Analysis
* **Planar Graph & Multi-Source Dijkstra Routing:** Parses PolyLine road Shapefiles, resolves intersections into topological nodes/edges, snaps service facilities, and computes true street-network catchment areas.
* **Euclidean Service Buffers & Web Map Overlay:** Computes service coverage buffers in projected UTM coordinates and transforms coordinates to WGS84 (`Lat/Lon`) for Leaflet/OpenStreetMap overlay.

### 5. Interactive AI Planning Agent & Live DOM Controller
* Connects to a local **FastAPI + Groq LLM** backend (`/api/ai/chat`) with live project context injection (`projectContext()`).
* Executes natural-language commands via `applyAgentActions` to update population, edit land-use areas, modify standards, trigger CA–Markov simulations, generate RSMG zoning maps, and switch views.
* Generates automated preliminary **SWOT** diagnostics and **TOWS** strategic planning matrices.

### 6. Embedded In-Browser Python Environment (Pyodide)
* Runs live Python scripts (including `pandas` via `micropip`) directly in the browser against active project variables (`app_results`, `app_raw_rows`, `app_standards`, `app_population`).

---

## 🛠️ Technology Stack

| Layer | Technologies |
| :--- | :--- |
| **Frontend Core** | HTML5, CSS3, Vanilla JavaScript (ES6+), SVG Charts |
| **3D Graphics & WebGL** | Three.js (`r128`), `OrbitControls`, `PCFSoftShadowMap`, Raycasting |
| **Client Database** | Browser `localStorage`, JSON Schema Serialization, Binary `.shp`/`.dbf` Parsers |
| **In-Browser Python** | Pyodide (WebAssembly), `pandas`, `micropip` |
| **AI Backend Server** | Python 3.9+, FastAPI, Uvicorn, HTTPX, Groq API (`llama-3.3-70b-versatile`) |
| **Offline Python GIS Tools** | `geopandas`, `shapely`, `pyproj`, `pandas`, `numpy` |
| **Spatial & Quantitative Models** | CA–Markov, Multi-Source Dijkstra, Shoelace Area, Spatial Grid Hashing |

---

## 💻 Installation & Environment Setup (CMD / Terminal Guide)

ULE's core web interface runs directly in any modern browser. To run the **AI Planning Agent backend** and the **Offline Python GIS Preprocessing Scripts**, install the required Python packages via Command Prompt (`cmd`) or PowerShell.

### 1. Prerequisites
* **Python 3.9 or higher** installed and added to system `PATH`.
* A modern WebGL-enabled browser (**Google Chrome**, **Microsoft Edge**, or **Firefox**).
* A free **Groq API Key** from [Groq Console](https://console.groq.com/) (only required for the AI Agent).

### 2. Clone or Download the Project
```cmd
git clone [https://github.com/Rfghadiri/urban_landuse_evaluator_html_pwa.git](https://github.com/Rfghadiri/urban_landuse_evaluator_html_pwa.git)
cd urban_landuse_evaluator_html_pwa
