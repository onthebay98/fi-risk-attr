fi-risk-attr/
├─ README.md                 # (empty for now)
├─ .gitignore                # (optional; can add later)
├─ .env.example              # (placeholders for API keys later)
├─ configs/                  # YAML/TOML configs (paths, data sources, risk settings)
├─ data/                     # lightweight local data cache (never commit secrets)
│  ├─ external/              # FRED/Treasury/Bloomberg pulls
│  ├─ raw/                   # original input files (holdings, curves)
│  ├─ interim/               # cleaned/normalized tables
│  └─ processed/             # feature/curve objects ready for analytics
├─ docs/                     # notes/specs/math derivations
├─ notebooks/                # ad-hoc exploration (IPYNB or .py)
├─ scripts/                  # small command-line helpers (e.g., fetch_fred.py later)
├─ src/
│  └─ fi_risk/               # project package
│     ├─ __init__.py
│     ├─ io/                 # loaders/writers (CSV, SQL, APIs)
│     │  ├─ loaders/
│     │  └─ writers/
│     ├─ core/               # the analytics engine
│     │  ├─ curves/          # zero-curve bootstrap, interpolation
│     │  ├─ pricing/         # bond pricing/yield
│     │  ├─ risk/            # duration, DV01, convexity, KRD
│     │  └─ attribution/     # Brinson-Fachler / YC decomposition
│     ├─ viz/                # plotting + dashboard adapters
│     │  ├─ plots/
│     │  └─ dashboards/
│     └─ cli/                # tiny CLI entrypoints (e.g., `fi-risk compute --asof ...`)
├─ tests/                    # unit/integration tests (pytest)
│  ├─ unit/
│  └─ integration/
└─ tmp/                      # ephemeral runs, logs, scratch (gitignored)
