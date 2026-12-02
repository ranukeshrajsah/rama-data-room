---
domain_id: AIIS-26-140
title: Software, Tools, Standards and Protocols Catalog — AIIS Implementation Ecosystem
version: 1.0
status: draft
created: 2026-11-29
last_updated: 2026-11-29
author_agent: agent-refcollections
keywords: [software catalog, tools, frameworks, PyTorch, TensorFlow, ONNX, standards, protocols, OWL, SPARQL, IEEE, ISO, interoperability]
evidence_labels: [ESTABLISHED, EMERGING]
corpus_id: ai_information_sciences
corpus_path: complete_fields/ai_information_sciences_full/26_REFERENCE_COLLECTIONS/CH140_SOFTWARE_TOOLS_STANDARDS_PROTOCOLS_CATALOG.md
document_type: chapter
last_reviewed: 2026-11-29
---

# Software, Tools, Standards and Protocols Catalog — AIIS Implementation Ecosystem

## Abstract

This chapter catalogs the software, tools, standards and protocols that constitute the AIIS implementation ecosystem. Software entries cover machine-learning frameworks (PyTorch, TensorFlow, JAX, scikit-learn, Hugging Face), model-serving and optimization stacks (ONNX, TensorRT, vLLM, Triton), data and engineering platforms (pandas, Spark, Kubernetes, MLflow), and agent/RAG tooling (LangChain, LlamaIndex). Standards and protocols cover formal specifications governing interoperability and governance: semantic-web standards (RDF, RDFS, OWL, SPARQL), metadata/cataloging standards (Dublin Core, MARC21, schema.org, PREMIS, OAIS), AI governance and risk standards (ISO/IEC 42001, ISO/IEC 23894, NIST AI RMF, IEEE 7000 series), legal instruments (EU AI Act), data and exchange formats (JSON Schema, OpenAPI, Parquet, Arrow, RFC 4180 CSV), and communication protocols (HTTP/REST, gRPC, OAuth 2.0/OpenID Connect, IEEE 754 floating point). Each entry records name, type, division, key facts and status. Only real, publicly documented software and standards are listed; versions change rapidly, so entries note approximate release lineage rather than pinned versions.

## Keywords

software, frameworks, PyTorch, TensorFlow, ONNX, vLLM, standards, OWL, SPARQL, ISO/IEC 42001, NIST AI RMF, EU AI Act, interoperability

## 1. Purpose and Schema

The corpus knowledge model defines `Software` (runnable systems/libraries), `Standard` (formal specifications) and `Protocol` (communication/interaction specifications). Entries follow: **Name**, **Type**, **Division(s)**, **Key facts**, **Status**. Software entries note primary language, license class and domain; standards entries note issuing body and scope. Version numbers are indicative only — the ecosystem evolves rapidly [ESTABLISHED as caveat].

## 2. Machine Learning and Deep Learning Frameworks

**PyTorch** — Software; Division 20/05. Open-source tensor framework with dynamic computation graphs; dominant research and production DL framework (Paszke et al., 2019); ecosystem includes torchvision, torchaudio, PyTorch Lightning [ESTABLISHED]. Status: [ESTABLISHED].

**TensorFlow / Keras** — Software; Division 20/05. Google-origin static-graph (TF2 eager) framework; Keras is the high-level API now integrated into TF; dominant in industry and mobile/edge (TFLite) [ESTABLISHED]. Status: [ESTABLISHED].

**JAX / Flax / Optax** — Software; Division 20/05. Google functional-composition framework enabling JIT, autodiff and transforms (vmap, pmap); favored for research-scale and TPU workloads (Bradbury et al., 2018) [ESTABLISHED]. Status: [ESTABLISHED].

**scikit-learn** — Software; Division 04. Python library of classical ML algorithms with uniform estimator API; the standard for tabular ML [ESTABLISHED]. Status: [ESTABLISHED].

**Hugging Face Transformers / Datasets / Hub** — Software; Division 06/07/08. Model zoo and library hosting thousands of pretrained models with unified APIs; the de facto distribution channel for open models [ESTABLISHED]. Status: [ESTABLISHED].

**XGBoost / LightGBM / CatBoost** — Software; Division 04/13. Gradient-boosting libraries dominating tabular competitions [ESTABLISHED]. Status: [ESTABLISHED].

**Pandas / NumPy / SciPy** — Software; Division 13/02. Core data manipulation and numerical computing libraries; the substrate of the Python data stack [ESTABLISHED]. Status: [ESTABLISHED].

**Spark / PySpark / Ray** — Software; Division 13/17/20. Distributed data-processing and ML frameworks; Spark for batch/streaming ETL, Ray for distributed training/serving [ESTABLISHED]. Status: [ESTABLISHED].

**MLflow / Weights & Biases / Kubeflow** — Software; Division 20. Experiment tracking, model registry and pipeline orchestration for MLOps [ESTABLISHED]. Status: [ESTABLISHED].

## 3. Model Interchange, Optimization and Serving

**ONNX (Open Neural Network Exchange)** — Standard+Software; Division 20. Open format for representing and exchanging deep-learning models across frameworks; ONNX Runtime executes them [ESTABLISHED]. Status: [ESTABLISHED].

**TensorRT / TensorRT-LLM** — Software; Division 20. NVIDIA inference optimizer generating optimized kernels; TensorRT-LLM targets LLM serving [ESTABLISHED]. Status: [ESTABLISHED].

**vLLM** — Software; Division 20. High-throughput LLM serving engine implementing PagedAttention and continuous batching (Kwon et al., 2023) [EMERGING→ESTABLISHED]. Status: [EMERGING].

**Triton Inference Server / TorchServe / TF Serving** — Software; Division 20. Multi-model serving frameworks supporting batching, versioning and ensemble pipelines [ESTABLISHED]. Status: [ESTABLISHED].

**llama.cpp / Ollama / LM Studio** — Software; Division 20/06. CPU/GPU local inference engines for quantized open-weight LLMs; democratized on-device deployment [EMERGING]. Status: [EMERGING].

**RAPIDS / cuDF / cuML** — Software; Division 13/20. GPU-accelerated dataframe and ML libraries for large-scale analytics [ESTABLISHED]. Status: [ESTABLISHED].

**Dask / Vaex / Polars** — Software; Division 13. Out-of-core and parallel dataframe engines handling datasets beyond memory [ESTABLISHED]. Status: [ESTABLISHED].

**Airflow / Prefect / Dagster / dbt** — Software; Division 17. Workflow orchestration and data transformation tools for pipelines [ESTABLISHED]. Status: [ESTABLISHED].

**Elasticsearch / OpenSearch / Solr** — Software; Division 16/17. Distributed search and analytics engines built on inverted indexes and aggregations [ESTABLISHED]. Status: [ESTABLISHED].

**Neo4j / TigerGraph / Apache AGE / JanusGraph** — Software; Division 09/17. Graph databases supporting property-graph and RDF/SPARQL models [ESTABLISHED]. Status: [ESTABLISHED].

**Qdrant / Weaviate / Milvus / Pinecone / FAISS** — Software; Division 16/06. Vector databases and approximate-nearest-neighbor libraries powering semantic search and RAG [EMERGING]. Status: [EMERGING].

**OpenCV / spaCy / NLTK / Stanford CoreNLP / Stanza** — Software; Division 08/07. Computer-vision and NLP toolkits for classical pipelines [ESTABLISHED]. Status: [ESTABLISHED].

**Label Studio / Prodigy / BRAT / Doccano** — Software; Division 13/21. Data annotation platforms supporting human-in-the-loop labeling [ESTABLISHED]. Status: [ESTABLISHED].

**Optuna / Ray Tune / Hyperopt / Nevergrad** — Software; Division 04/20. Hyperparameter optimization frameworks implementing Bayesian optimization and evolutionary search [ESTABLISHED]. Status: [ESTABLISHED].

**TensorBoard / MLflow UI / W&B** — Software; Division 20. Experiment visualization and tracking dashboards [ESTABLISHED]. Status: [ESTABLISHED].

**Jupyter / JupyterLab / Google Colab** — Software; Division 13/19. Interactive notebook environments standard in data science [ESTABLISHED]. Status: [ESTABLISHED].

**Streamlit / Gradio / Dash** — Software; Division 19/20. Low-code frameworks for ML application frontends [ESTABLISHED]. Status: [ESTABLISHED].

**Docker / Kubernetes / Terraform / Ansible** — Software; Division 20/17. Containerization, orchestration and infrastructure-as-code underpinning MLOps [ESTABLISHED]. Status: [ESTABLISHED].

**PostgreSQL / MySQL / DuckDB / ClickHouse / Snowflake / BigQuery / Databricks** — Software; Division 17. Relational, analytical and cloud data platforms spanning OLTP to OLAP [ESTABLISHED]. Status: [ESTABLISHED].

## 4. Agent, RAG and LLM Tooling

**LangChain / LangGraph** — Software; Division 06/10. Framework for composing LLM pipelines, chains, agents and stateful graphs [EMERGING]. Status: [EMERGING].

**LlamaIndex** — Software; Division 06/16. Data-framework for RAG: ingestion, indexing, retrieval and querying over documents [EMERGING]. Status: [EMERGING].

**AutoGen / CrewAI / Semantic Kernel** — Software; Division 10. Multi-agent orchestration frameworks (Microsoft, community, and OpenAI-ecosystem respectively) [EMERGING]. Status: [EMERGING].

**LiteLLM / OpenRouter** — Software; Division 06/20. Unified APIs proxying multiple model providers [EMERGING]. Status: [EMERGING].

## 5. Semantic Web, Metadata and Knowledge Standards

**RDF / RDFS / OWL** — Standard family; Division 09/15/16. W3C standards for graph-structured knowledge representation: RDF triples, RDFS schema vocabulary, OWL description-logic ontologies [ESTABLISHED]. Status: [ESTABLISHED].

**SPARQL** — Standard/Protocol; Division 09/15/16. W3C query language for RDF graphs [ESTABLISHED]. Status: [ESTABLISHED].

**JSON-LD** — Standard; Division 15/17. JSON serialization of linked data; bridges web APIs and semantic web [ESTABLISHED]. Status: [ESTABLISHED].

**Dublin Core (DCMI)** — Standard; Division 15/18. Fifteen-element metadata vocabulary for resource description [ESTABLISHED]. Status: [ESTABLISHED].

**MARC21 / BIBFRAME** — Standard family; Division 15/18. Library-of-Congress bibliographic formats; BIBFRAME is the linked-data successor to MARC [ESTABLISHED]/[EMERGING]. Status: mixed.

**schema.org** — Standard/Vocabulary; Division 15/16. Search-engine-backed structured-data vocabulary for web markup [ESTABLISHED]. Status: [ESTABLISHED].

**PREMIS / METS / BagIt / WARC** — Standard family; Division 18. Digital-preservation metadata, structural metadata, content packaging and web-archive formats [ESTABLISHED]. Status: [ESTABLISHED].

**OAIS (ISO 14721)** — Standard; Division 18. Reference model for archival information systems [ESTABLISHED]. Status: [ESTABLISHED].

**DDEX / ONIX / JATS** — Standard family; Division 15/18. Publishing-industry metadata and article-exchange standards [ESTABLISHED]. Status: [ESTABLISHED].

## 6. Data, Exchange and Communication Protocols

**JSON / JSON Schema / OpenAPI (Swagger)** — Standard family; Division 17/20. JSON data format, its validation schema, and API-description specification [ESTABLISHED]. Status: [ESTABLISHED].

**CSV (RFC 4180) / Parquet / Apache Arrow** — Standard family; Division 17. Tabular data formats: CSV text, Parquet columnar, Arrow in-memory columnar [ESTABLISHED]. Status: [ESTABLISHED].

**Protocol Buffers / Apache Avro / FlatBuffers** — Standard family; Division 17. Binary serialization formats with schema evolution [ESTABLISHED]. Status: [ESTABLISHED].

**HTTP / REST / GraphQL / gRPC** — Protocol family; Division 17/20. Web API paradigms: REST resources, GraphQL query language, gRPC binary RPC [ESTABLISHED]. Status: [ESTABLISHED].

**OAuth 2.0 / OpenID Connect / JWT** — Protocol family; Division 20/22. Delegated authorization and authentication standards [ESTABLISHED]. Status: [ESTABLISHED].

**WebSocket / SSE / MQTT / AMQP / NATS** — Protocol family; Division 20/17. Real-time streaming and messaging protocols for interactive systems, event-driven pipelines and IoT [ESTABLISHED]. Status: [ESTABLISHED].

**Kafka / Pulsar event-streaming platforms** — Software+Protocol; Division 17/20. Distributed log systems providing durable, replayable event streams for data and agent pipelines [ESTABLISHED]. Status: [ESTABLISHED].

**IEEE 754 / ISO/IEC 10967** — Standard family; Division 02/20. Floating-point arithmetic and numerical computation standards; IEEE 754-2019 defines binary16–128 formats [ESTABLISHED]. Status: [ESTABLISHED].

**Unicode / UTF-8 / ISO 639** — Standard family; Division 07/15. Character encoding and language-code standards [ESTABLISHED]. Status: [ESTABLISHED].

**ISO 8601 / RFC 3339** — Standard family; Division 13/17. Date-time representation standards [ESTABLISHED]. Status: [ESTABLISHED].

**SKOS / ISO 25964** — Standard family; Division 15. Simple Knowledge Organization System for thesauri and vocabularies; ISO 25964 governs thesaurus construction [ESTABLISHED]. Status: [ESTABLISHED].

**CIDOC-CRM / FRBRoo** — Standard family; Division 15/18. Ontologies for cultural-heritage and bibliographic entities enabling museum/library data integration [ESTABLISHED]. Status: [ESTABLISHED].

**IIIF (International Image Interoperability Framework)** — Standard/Protocol; Division 18. APIs for interoperable image delivery in digital libraries and cultural heritage [ESTABLISHED]. Status: [ESTABLISHED].

**OAI-PMH / SRU / Z39.50** — Protocol family; Division 15/16/18. Metadata harvesting (Open Archives Initiative), search/retrieve URL service, and the classic information-retrieval protocol for library catalogs [ESTABLISHED]. Status: [ESTABLISHED].

**TEI / EPUB / PDF/A / JATS** — Standard family; Division 15/18. Text encoding (Text Encoding Initiative), ebook format, archival PDF and journal article tagging standards [ESTABLISHED]. Status: [ESTABLISHED].

**ISO 19115 / GeoSPARQL / IIIF** — Standard family; Division 15/23. Geospatial metadata, geospatial linked data and image interoperability [ESTABLISHED]. Status: [ESTABLISHED].

**Kubernetes-style CRDs / AsyncAPI** — Standard family; Division 20. API specifications for extending orchestrators and describing event-driven APIs [EMERGING]. Status: [EMERGING].

## 7. AI Governance, Safety and Risk Standards

**ISO/IEC 42001** — Standard; Division 22. AI management system standard (2023), analogous to ISO 27001 for information security [EMERGING]. Status: [EMERGING].

**ISO/IEC 23894** — Standard; Division 22. AI risk-management guidance (2023) [EMERGING]. Status: [EMERGING].

**NIST AI Risk Management Framework (AI RMF 1.0)** — Standard/Framework; Division 22. US voluntary framework for trustworthy AI across govern/map/measure/manage functions (2023) [ESTABLISHED]. Status: [ESTABLISHED].

**IEEE 7000 Series** — Standard family; Division 22. IEEE standards for ethical system design (IEEE 7000-2021), algorithmic bias (IEEE 7003), transparency (IEEE 7001) [EMERGING]. Status: [EMERGING].

**EU AI Act (Regulation 2024/1689)** — Legal instrument; Division 22. Risk-tiered AI regulation with prohibited practices, high-risk obligations and GPAI rules; entered force August 2024 with phased application [ESTABLISHED]. Status: [ESTABLISHED].

**GDPR / CCPA / data-protection laws** — Legal instruments; Division 22. Personal-data protection frameworks shaping AI data practices [ESTABLISHED]. Status: [ESTABLISHED].

**OWASP Top 10 for LLM Applications** — Framework; Division 22/21. Community-maintained security risks for LLM apps (injection, sensitive disclosure, supply chain) [EMERGING]. Status: [EMERGING].

**Supply-chain security standards (SLSA / in-toto / sigstore / SPDX / CycloneDX)** — Standard family; Division 20/22. Software bill of materials (SBOM), provenance attestation and signing frameworks securing AI/ML supply chains [EMERGING]. Status: [EMERGING].

**Model Cards / Datasheets for Datasets / Croissant metadata** — Standard-like documentation practices; Division 22/13. Structured documentation frameworks for model and dataset transparency (Mitchell et al., 2019; Gebru et al., 2021; Akhtar et al., 2024) [ESTABLISHED]. Status: [ESTABLISHED].

**C2PA / Content Credentials** — Standard; Division 22/08. Cryptographic provenance standard for media content addressing synthetic-media detection [EMERGING]. Status: [EMERGING].

## 7a. Emerging AI-Specific Formats and Protocols

**GGUF / Safetensors / ONNX model formats** — Standard family; Division 20/06. Portable model weight formats enabling distribution and local inference [EMERGING/ESTABLISHED]. Status: [ESTABLISHED] for safetensors/ONNX, [EMERGING] for GGUF.

**Model Context Protocol (MCP)** — Protocol; Division 06/10. Anthropic's open protocol standardizing tool/resource access for LLM agents (2024) [EMERGING]. Status: [EMERGING].

**Agent-to-Agent protocol (A2A) / ACP** — Protocol family; Division 10. Emerging interoperability standards for agent communication and capability advertisement (Google A2A, 2025) [EMERGING]. Status: [EMERGING].

**Function-calling / tool-use API specifications** — Standard family; Division 06/10. Provider-specific schemas (OpenAI, Anthropic, Google) for structured tool invocation; convergence toward interoperable specs is nascent [EMERGING]. Status: [EMERGING].

**ML-BOM / SPDX AI / CycloneDX ML-BOM** — Standard family; Division 22/20. Bill-of-materials standards extending SBOM concepts to models, datasets and training data [EMERGING]. Status: [EMERGING].

**PROV-O / W3C provenance standards** — Standard; Division 15/18. W3C PROV ontology for representing data provenance — directly applicable to dataset/model lineage [ESTABLISHED]. Status: [ESTABLISHED].

## 8. Interoperability and Ecosystem Notes

The ecosystem's interoperability rests on a few keystone standards: ONNX for model exchange, Hugging Face Hub format for distribution, JSON-LD/schema.org for web data semantics, SPARQL for knowledge graphs, and OpenAPI for service contracts [ESTABLISHED]. Fragmentation persists: competing formats (Parquet vs Arrow IPC vs Feather), serialization choices and cloud-vendor lock-in create integration costs [CONTESTED]. Governance standards are converging slowly — ISO 42001 and NIST AI RMF are complementary but not identical, and certification practices are immature [EMERGING].

## 9. Catalog Maintenance and Versioning Notes

Software catalogs decay faster than any other reference type: APIs change, packages are deprecated, licenses shift, and cloud services rebrand or discontinue. Entries therefore record *project families and institutional homes* rather than pinned versions; readers needing reproducibility must consult lockfiles, container images and dated documentation. Standards evolve through versioned revisions (e.g., OWL 2, SPARQL 1.1, ISO/IEC 42001:2023) and governance instruments through amendments (EU AI Act implementing acts) — catalog entries note issuing bodies and approximate dates rather than claiming finality. A specific hazard is *standards-vs-practice gaps*: formal standards (e.g., RDF/OWL) coexist with de facto practices (JSON-LD, schema.org) that are more widely deployed than the formal stack; the catalog records both without conflating them [ESTABLISHED]. Security-sensitive entries (protocols, governance standards) carry additional caveat: compliance claims require legal review, and this catalog provides orientation, not certification advice [ESTABLISHED].

## 10. Domain-Specific Software and Libraries

**Biopython / RDKit / DeepChem / AlphaFold DB tools** — Software; Division 23. Computational-biology libraries for sequence, structure and chemistry workflows [ESTABLISHED]. Status: [ESTABLISHED].

**MONAI / nibabel / SimpleITK / 3D Slicer** — Software; Division 23/08. Medical-imaging libraries and platforms for DICOM/NIfTI processing [ESTABLISHED]. Status: [ESTABLISHED].

**FinBERT / Qlib / backtrader / Zipline** — Software; Division 23. Financial NLP models and algorithmic-trading/backtesting frameworks [ESTABLISHED/EMERGING]. Status: mixed.

**GROMACS / OpenMM / LAMMPS / OpenFOAM** — Software; Division 23/02. Molecular-dynamics and CFD simulators; AI surrogates increasingly augment them [ESTABLISHED]. Status: [ESTABLISHED].

**Qiskit / Cirq / PennyLane** — Software; Division 12/02. Quantum-computing SDKs for algorithm development and quantum ML [EMERGING]. Status: [EMERGING].

**ROS / ROS 2 / MoveIt / Gazebo** — Software; Division 11. Robot operating system, motion planning and simulation frameworks [ESTABLISHED]. Status: [ESTABLISHED].

**CARLA / Isaac Sim / MuJoCo / PyBullet / Habitat** — Software; Division 11. Robotics and embodied-AI simulators for training and evaluation [ESTABLISHED]. Status: [ESTABLISHED].

**DVC / LakeFS / Pachyderm** — Software; Division 17/20. Data versioning and experiment-tracking systems for reproducible pipelines [ESTABLISHED]. Status: [ESTABLISHED].

**Great Expectations / Soda / dbt tests / Monte Carlo** — Software; Division 17/20. Data-quality validation frameworks [ESTABLISHED]. Status: [ESTABLISHED].

**Supabase / Firebase / PostgreSQL+pgvector** — Software; Division 17/20. Backend platforms with integrated vector-search capabilities [ESTABLISHED]. Status: [ESTABLISHED].

## 11. Limitations and Open Problems

Software entries decay rapidly: framework APIs, model formats and serving stacks change on ~yearly cycles, so the catalog cannot pin versions [ESTABLISHED caveat]. Standards coverage is uneven — strong for semantic web and preservation, weaker for agent interoperability and model provenance (emerging efforts: ML-BOM, SPDX AI, C2PA for media provenance) [EMERGING]. Open problems include standardized agent-to-agent protocols, portable evaluation harnesses, and governance standards that keep pace with deployment velocity [EMERGING].

## Conclusion / Synthesis

AIIS runs on a layered software and standards stack: frameworks implement architectures, interchange formats enable portability, protocols connect services, and governance standards attempt to constrain risk. This catalog indexes the canonical entries; Chapters 17 (AIIS-17-xxx), 20 (AIIS-20-xxx) and 22 (AIIS-22-xxx) develop the underlying systems and governance in depth.

## Cross-References

- Chapter 100 (MLOps/LLMOps; AIIS-20-100) — software lifecycle context
- Chapter 106 (Ethical Foundations of AI; AIIS-22-106) — governance context
- Chapter 136 (Algorithms Catalog; AIIS-26-136) — algorithms implemented in these tools
- Chapter 139 (Datasets and Benchmarks; AIIS-26-139) — data formats and benchmarks

## References / Further Reading

- Paszke, A. et al. (2019). "PyTorch: An Imperative Style, High-Performance Deep Learning Library." NeurIPS 2019.
- Abadi, M. et al. (2016). "TensorFlow: A System for Large-Scale Machine Learning." OSDI 2016.
- Bradbury, J. et al. (2018). "JAX: Composable Transformations of Python+NumPy Programs." GitHub.
- W3C. "Resource Description Framework (RDF), RDF Schema, OWL 2, SPARQL 1.1" recommendations. w3.org.
- Kwon, W. et al. (2023). "Efficient Memory Management for Large Language Model Serving with PagedAttention" (vLLM). SOSP 2023.
- Mitchell, M. et al. (2019). "Model Cards for Model Reporting." FAT* 2019.
- Gebru, T. et al. (2021). "Datasheets for Datasets." CACM 64(12).
- ISO/IEC 42001:2023. *Artificial intelligence — Management system.*
- ISO/IEC 23894:2023. *Artificial intelligence — Guidance on risk management.*
- NIST AI 100-1 (2023). *Artificial Intelligence Risk Management Framework (AI RMF 1.0)*.
- European Parliament & Council. Regulation (EU) 2024/1689 (AI Act).
- Cormack, G. V., Clarke, C. L. A. & Buettcher, S. (2009). "Reciprocal Rank Fusion Outperforms Condorcet and Individual Rank Learning Methods." SIGIR 2009.
