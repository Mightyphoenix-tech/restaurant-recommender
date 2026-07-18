```mermaid
graph TD
    A[UCI Restaurant CSV] --> B(Data Preprocessing)
    B --> C{User-Item Matrix}
    C --> D[Memory-Based: Cosine Similarity]
    C --> E[Model-Based: ALS Factorization]
    D --> F[Evaluation: RMSE & Precision@K]
    E --> F
    F --> G[Select Best Model]
    G --> H[Serialize to model.pkl]
    H --> I[FastAPI Server]
    I --> J((User Request /recommend))
    J --> I