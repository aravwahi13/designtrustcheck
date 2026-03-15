# Viva Questions and Answers

1. **Why did you choose Logistic Regression instead of deep learning?**  
   Logistic Regression is fast, interpretable, and suitable for a small dataset. It gives a strong baseline that is easy to explain in an academic setting.

2. **What features did you use and why?**  
   TF-IDF captures word usage patterns, while extra features (length, exclamation count, rating) capture suspicious writing style and rating behavior.

3. **How is the trust score calculated?**  
   We use the predicted probability of the “genuine” class from the classifier.

4. **What are the limitations of the current system?**  
   The demo dataset is small, and the model does not use reviewer network behavior or advanced semantic understanding.

5. **How would you improve accuracy?**  
   Use large datasets, transformer-based models, and include behavioral and network signals.

6. **How can this system be deployed at scale?**  
   Replace SQLite with PostgreSQL, containerize with Docker, and expose a REST API.

7. **How does this differ from platform moderation?**  
   It is independent and user-facing, giving transparent trust scores rather than hidden moderation.
