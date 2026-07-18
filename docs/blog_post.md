```markdown
# Building a Restaurant Recommendation Engine from Scratch

When you open Netflix or Spotify, you are met with a wall of perfectly curated content. But how does the machine actually know what you want? To understand this, I built a restaurant recommendation engine from scratch using Collaborative Filtering.

## The Problem
I used the UCI Restaurant dataset, which contains ratings (0, 1, 2) from 138 users across 130 restaurants. The challenge? The matrix is over 90% sparse. Most users haven't visited most restaurants.

## The Approach
I implemented two distinct approaches to solve this:

1. **Memory-Based (Cosine Similarity):** I calculated the "angle" between user taste vectors. To ensure we compared *taste* rather than *generosity*, I mean-centered the ratings by subtracting each user's average score. 
2. **Model-Based (Alternating Least Squares):** Because memory-based approaches struggle with sparse data, I implemented Matrix Factorization. I broke the sparse matrix into two dense latent feature matrices (Users x Features, Items x Features). By alternating between fixing one matrix and solving for the other using linear algebra, the model learned hidden taste dimensions.

## The Results & Deployment
I evaluated both models using a custom train/test split that hid 3 ratings per user. While Cosine Similarity was fast to train, ALS provided better generalization on unseen data. Finally, I wrapped the ALS model in a FastAPI server, allowing users to send a GET request with their User ID and receive top 5 restaurant recommendations in JSON format.

Building this system taught me that recommendation engines aren't magic—they are a combination of linear algebra, careful data handling, and solid software engineering.
```

