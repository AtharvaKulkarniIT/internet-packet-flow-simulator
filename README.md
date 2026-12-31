## 📦 Internet Packet Flow Simulator

Visualize and simulate internet packet routing using graph-based Max-Flow algorithms. Built using **React + React Flow** for frontend and **C++** for high-performance backend algorithms served via **Flask** `server.py`

---

### Setup and run

Install Python 3, Node.js, npm, and a C++17 compiler (`g++`; MinGW-w64 works on Windows).

#### Windows (PowerShell)

From the repository root, build the solver and install the API dependencies:

```powershell
g++ -std=c++17 backend\main.cpp backend\dinic.cpp backend\edmonds_karp.cpp backend\goldberg_tarjan.cpp backend\mcmf.cpp backend\boykov_kolmogorov.cpp -o backend\flow_solver.exe
python -m pip install -r requirements.txt
```

Start the API in one terminal:

```powershell
python server.py
```

Start the frontend in another:

```powershell
cd frontend
npm ci
npm run dev
```

#### Linux

From the repository root, build the solver and install the API dependencies:

```bash
g++ -std=c++17 backend/main.cpp backend/dinic.cpp backend/edmonds_karp.cpp backend/goldberg_tarjan.cpp backend/mcmf.cpp backend/boykov_kolmogorov.cpp -o backend/flow_solver
python3 -m pip install -r requirements.txt
```

Run `python3 server.py` from the repository root, then in another terminal run:

```bash
cd frontend
npm ci
npm run dev
```

Open the Vite URL shown in the terminal. The Vite dev server proxies `/run-algo` to the Flask API on port 5000.

#### Docker

Build and run the complete app (frontend, API, and Linux solver) in one container:

```bash
docker build -t internet-packet-flow-simulator .
docker run --rm -p 5000:5000 internet-packet-flow-simulator
```

Open `http://localhost:5000`.

---

## 🚀 Project Overview

* Interactive UI to **add/delete routers (nodes)** and **connections (edges)**
* Select **source/destination nodes**
* Run simulations using **Dinic’s**, **Edmonds-Karp**, **Goldberg-Tarjan**, **MCMF**, or **Boykov-Kolmogorov**
* **Visual flow animation** on the React Flow canvas
* Backed by **high-performance C++** for real-time simulation

---

## ⚙️ Algorithms

The API algorithm values are `dinic`, `edmonds_karp`, `goldberg_tarjan`, `mcmf`, and `bk`.

| API value | Implementation in this repository | Time complexity | Space complexity |
| --- | --- | --- | --- |
| `dinic` | Dinic level graph with blocking-flow DFS | `O(V^2 E)` worst case | `O(V + E)` |
| `edmonds_karp` | Edmonds-Karp with a dense capacity matrix; BFS scans all vertices | `O(V^3 E)` worst case for this matrix-based implementation | `O(V^2)` |
| `goldberg_tarjan` | Push-relabel with dense capacity and flow matrices | `O(V^2 E)` worst-case upper bound | `O(V^2)` |
| `mcmf` | Successive shortest augmenting paths using Bellman-Ford; each input edge gets cost 1 | `O(F V E)` | `O(V + E)` |
| `bk` | Custom source/sink tree-growth and adoption implementation inspired by Boykov-Kolmogorov | No established worst-case bound; source comment gives a rough practical estimate of `O(E F)` | `O(V^2 + E)` |

`V` is the number of vertices, `E` the number of input edges, and `F` the integer max-flow value. These bounds describe the core algorithms, not JSON output formatting. The project implements max-flow algorithms, not a separate min-cut solver; the API reports flow values and edge flows, but does not return a cut partition.

---

## 📁 Project Structure

```bash
internet-packet-simulator/
├── backend/
│   ├── main.cpp
│   ├── dinic.cpp
│   ├── edmonds_karp.cpp
│   ├── goldberg_tarjan.cpp
│   ├── mcmf.cpp
│   ├── boykov_kolmogorov.cpp
│   ├── *.h
├── server.py
├── requirements.txt
├── Dockerfile
├── frontend/
│   ├── src/
│   ├── index.html
│   └── vite.config.js
```

Tailwind is not enabled: its CSS directives were commented out. The unused Tailwind, PostCSS, and Autoprefixer setup has been removed; the app keeps its custom `RouterGraph.css` styles.

Dependabot opens weekly frontend dependency PRs for minor and patch updates. The CI workflow runs the frontend test/build and compiled C++ solver/API tests on Linux and Windows for every push and pull request. In GitHub repository settings, enable **Allow auto-merge** and require `verify (ubuntu-latest)` and `verify (windows-latest)` on `main` before relying on Dependabot auto-merge.

---

![Goldberg-Tarjan](https://drive.google.com/uc?export=view\&id=1EO94TVLGvs_zFypz4iOCCLIHQD0z7iFZ)

---

## 📄 License

This project is licensed under the **[MIT License](LICENSE)** — use freely, modify and distribute with attribution.




