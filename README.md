#  Restaurant Recommender Engine

A production-style collaborative filtering recommendation engine that predicts restaurant ratings and serves them via a REST API. This project implements both memory-based (Cosine Similarity) and model-based (ALS Matrix Factorization) algorithms from scratch using NumPy.

##  Project Overview
The goal of this project is to build a recommendation system for the UCI Restaurant & Consumer dataset. The system learns user preferences based on past ratings (0, 1, 2) and predicts ratings for unvisited restaurants.

## Architecture
![Architecture Diagram](https://mermaid.ink/img/pako:eNptkE1qwzAMha9iS5w4Dl3QnXcohYAG2zFsmDFj6yZDih6sHcnOLpd0vx9_e_7hUXxIy9JyUdZZjQdZUbX90WYcTVdM2y3W0j-29I5jm5YB9E5KGRSl1mEJy8xNe5tGScyGjKxUh0oYh7RUJZbGKVrR4lFE-ZGGRFFJKaZ0S2u0nKsRvL9E9wnLFY_-B0WgxLm0Jxq5xjyNbpI4TYZ9L5K0QK_d6M2G5q6oYy6a6u1qxrQ7WqVbVd3a5Xa3W6Xa3a5Xa1MzIyMjIyMjIyMjIyMjIyMjIyMjIyMjIyMjIyMjIyMjIyMjIyMjIyMjIyMjIyMjIyMjIyMjIyMjIyMjIyMjL8Gwm_l8A)

##  Models Implemented
1. **Memory-Based CF (Cosine Similarity):** User-based and Item-based with bias correction.
2. **Model-Based CF (ALS):** Matrix Factorization using Alternating Least Squares (k=5, λ=0.1).

##  Evaluation Results
| Model | RMSE | Precision@5 | Inference Latency |
|---|---|---|---|
| Cosine User-Based | [Insert your RMSE] | [Insert your P@5] | [Insert Latency] ms |
| ALS (Matrix Fact.) | [Insert your RMSE] | [Insert your P@5] | [Insert Latency] ms |

##  How to Run

### 1. Setup Environment
```bash
pip install -r requirements.txt
```

### 2. Train the Model
Open and run `notebooks/04_matrix_factorization_and_als.ipynb` to train the ALS model and save `models/model.pkl`.

### 3. Serve the API
```bash
uvicorn src.api:app --reload
```
Visit `http://localhost:8000/docs` to interact with the API.

## 🔮 Future Improvements
- Implement implicit feedback ALS for clickstream data.
- Add content-based features (cuisine, price) for a hybrid model.
- Deploy to cloud infrastructure (AWS/Render) using Docker.


#### 2. Architecture Diagram (`docs/architecture.md`)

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
```