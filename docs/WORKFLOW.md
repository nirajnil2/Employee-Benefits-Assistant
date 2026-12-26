# Workflow

```mermaid
flowchart TD
    A[data/*.txt] --> B[Split by paragraph] --> C[Gemini embeddings]
    Q[POST /ask] --> V[Validate input] --> S[Semantic search: top 3]
    C --> S
    S --> L[Gemini: structured JSON answer] --> R[Check source numbers]
    R --> O[Response]
    R --> G[Log to queries.db]
```

Notes: this is a prototype with no login. queries.db stores question text,
so use test data only. The index is rebuilt after a restart.
