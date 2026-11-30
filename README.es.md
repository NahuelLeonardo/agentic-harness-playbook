<div align="right">
  <a href="./README.md">English</a> | <strong>Español</strong>
</div>

# Agentic Harness Playbook — Gobernanza Multi-Agente, Skills y Flujos de Entrega

Playbook práctico de referencia para operar **múltiples agentes de IA** sobre repositorios de Data Warehouse, Power BI y Full-Stack evitando colisiones de archivos, contaminación de contexto y cambios sin verificar.

Además de las reglas de gobernanza, este repositorio documenta **cómo se divide la entrega analítica real con agentes de IA**:
- **Flujo ETL en 4 Fases con compuertas *Go/No-Go*:** separa explícitamente **Análisis Inicial -> Construcción -> Volcados y Conciliación -> Hilado Final de Negocio**.
- **Power BI a escala empresarial:** aislar **un chat dedicado por tablero / área de negocio** (evitando mezcla de contexto entre áreas) aplicando 4 etapas ordenadas dentro de cada chat.
- **Guardrails verificables en código:** propiedad exclusiva de archivos (`AGENTS.md` + `ownership_matrix.json`), skills modulares `SKILL.md` bajo demanda y validadores CLI.

![AI Engineering](https://img.shields.io/badge/AI%20Engineering-Multi--Agent%20Harness-1D4ED8)
![Python](https://img.shields.io/badge/Python-3.11+-3776AB?logo=python&logoColor=white)
![Governance](https://img.shields.io/badge/Governance-Fail--Closed%20Ownership%20%2B%20Stage%20Gates-047857)
![License](https://img.shields.io/badge/License-MIT-blue)

> **Nota:** Todos los roles, rutas y ejemplos corresponden al ecosistema sintético **NovaRetail**. No incluye reglas propietarias, sistemas reales ni credenciales de ninguna empresa.

---

## Flujos de Entrega Documentados (`workflows/` y `examples/`)

1. **[Flujo ETL en 4 Fases con Agentes](./workflows/etl-4-phase-agent-workflow.md):**
   - **Fase 1 — Análisis Inicial (Discovery):** DDLs de origen, `.graphml`, PK real de negocio, cursor incremental y riesgos de calidad (sin escribir ETL todavía).
   - **Fase 2 — Construcción del Pipeline:** extractor (Bash `COPY` / Python Parquet / API / SharePoint), DDL Bronze y vistas Silver deduplicadas.
   - **Fase 3 — Volcados y Conciliación:** volcados controlados / backfills, cuadre numérico **Origen vs. Bronze vs. Silver** y prueba de doble corrida idempotente.
   - **Fase 4 — Hilado Final de Negocio:** marts Gold cruzando dominios, reglas funcionales, regeneración de linaje y entrega a BI.
   - **Caso completo resuelto:** los 4 artefactos paso a paso en [`examples/etl-4-phase-walkthrough/`](./examples/etl-4-phase-walkthrough/).
2. **[Flujo Power BI — Un Chat por Tablero](./workflows/powerbi-chat-per-dashboard-workflow.md):**
   - Explica por qué en organizaciones con muchos tableros y áreas se trabaja con **un chat aislado por tablero/área** consumiendo Gold marts comunes, y cómo dentro de ese chat se sigue el orden **Alcance KPI -> Modelo y Query Folding -> Cuadre SQL vs. DAX -> Pulido de Negocio y Catálogo**.

---

## Inicio Rápido

```bash
# 1. Validar frontmatter YAML de skills, reglas compactas y cero solapamiento de propiedad
python scripts/validate_harness.py

# 2. Validar que el caso ETL en 4 fases cumple todas las compuertas Go/No-Go
python scripts/check_stage_gates.py examples/etl-4-phase-walkthrough

# 3. Probar el guardrail de propiedad de archivos (permitido vs. bloqueado)
python scripts/check_agent_ownership.py --role sql-dw-engine --files sql/02_silver_views.sql etl/loader.py
python scripts/check_agent_ownership.py --role sql-dw-engine --files frontend/src/App.tsx

# 4. Ejecutar tests automatizados
python tests/test_harness.py -v
```

---

## Registros de Decisiones de Arquitectura (ADRs)

- [ADR-001: Matriz de Propiedad Exclusiva de Archivos para Ejecución Multi-Agente](./docs/adr/001-file-ownership-multi-agent-matrix.md)
- [ADR-002: Skills Modulares Bajo Demanda e Higiene de Contexto](./docs/adr/002-modular-skills-and-context-hygiene.md)
