# TrustCheck – AI Based Fake Online Review Detection System

**Course:** CSET210 – Design Thinking and Innovation (DTI)  
**Team:** Aditya Patidar, Payal Kaushik, Aayush K. Singh, Arav Wahi  
**Domain:** Machine Learning / NLP  
**Tech Stack:** Python, Flask, scikit-learn, SQLite, HTML/CSS/JS

---

## 1. Problem Statement
Online reviews influence purchase decisions, but fake, paid, and bot-generated reviews mislead users and harm genuine sellers. Existing moderation systems are platform-controlled and not transparent to the consumer. With AI-generated reviews becoming more realistic, there is a need for an independent system that can automatically analyze reviews and flag suspicious content.

## 2. Real-World Motivation
As frequent online shoppers, we observed that ratings and reviews often feel inflated or unnatural. Fake reviews reduce trust, impact small businesses, and distort competition. A user-facing tool that provides a trust score and explanation can help buyers make more informed decisions.

## 3. Literature Review (Selected)
Research in opinion spam detection highlights several approaches:
- **Jindal & Liu (2008)** introduced the term *opinion spam* and presented early patterns for detecting fake reviews in e-commerce systems.  
- **Ott et al. (2011)** built a gold-standard deceptive review dataset and showed that linguistic features can outperform humans in deception detection.  
- **Mukherjee et al. (2011)** focused on *group spam* behavior, showing coordinated reviewer activity matters beyond text.  
- **Rayana & Akoglu (2015)** proposed collective models that combine review networks and metadata for stronger detection.  
Modern practice also applies transformer-based language models such as **BERT (Devlin et al., 2018)** to classify review text when compute resources allow.

We use these ideas to justify a hybrid design that combines text and lightweight behavioral features.

## 4. System Architecture
The system is a small web application with a local ML pipeline and a review store.

```mermaid
flowchart LR
  A[User Review Input] --> B[Preprocessing]
  B --> C[Feature Extraction]
  C --> D[ML Classifier]
  D --> E[Trust Score + Label]
  E --> F[SQLite Review Store]
  E --> G[Dashboard UI]
```

**Components**
- **Frontend UI:** Form to submit reviews and table to list recent predictions.
- **Backend API:** Flask routes for `POST /analyze` and `POST /api/analyze`.
- **ML Pipeline:** TF-IDF + Logistic Regression + handcrafted signals.
- **Database:** SQLite for storing review history.

## 5. Algorithm Explanation
We use a **baseline supervised classifier** because it is explainable and suitable for academic evaluation.

1. **Text preprocessing:** lowercasing, URL removal, punctuation cleanup.  
2. **TF-IDF vectorization:** unigrams + bigrams capture phrasing patterns common in spam.  
3. **Extra features:** review length, word count, exclamation marks, uppercase ratio, and rating.  
4. **Classifier:** Logistic Regression (simple, fast, explainable).  
5. **Trust score:** estimated probability of the “genuine” class.

This approach follows early academic methods while leaving room to upgrade to transformer-based models.

## 6. Step-by-Step Implementation
1. **Dataset preparation**: create a small demo dataset for reproducibility.  
2. **Preprocessing pipeline**: implement lightweight text cleaning.  
3. **Feature engineering**: add simple behavioral features.  
4. **Model training**: train TF-IDF + Logistic Regression.  
5. **Model saving**: store model artifacts for inference.  
6. **Web app**: build Flask routes and HTML templates.  
7. **Database**: persist review history for the dashboard.  
8. **Testing**: add unit tests for preprocessing and API response.

## 7. Full Source Code
All source files are located in the repository:
- `backend/` for Flask app and ML pipeline  
- `report/` for full report  
- `presentation/` for PPT outline, demo script, viva Q&A  

## 8. Test Cases
We cover the following:
- **Text cleaning** removes URLs and normalizes cases.  
- **Feature extraction** returns consistent shapes.  
- **API test** ensures `/api/analyze` returns label and trust score.

Tests can be run via:
```
pytest backend/tests
```

## 9. Performance Analysis
With the tiny demo dataset, the baseline classifier provides only a rough signal.  
On larger datasets (Yelp/Amazon), previous studies show:
- N-gram models can reach high accuracy on curated deceptive datasets.  
- Behavioral and network-based features improve robustness against coordinated spam.

We track standard metrics:
- Accuracy, Precision, Recall, F1  
- Confusion Matrix

The `backend/model/evaluate.py` script prints these metrics so they can be reported for the final submission.

## 10. Future Improvements
- Replace baseline classifier with BERT or RoBERTa for better semantic understanding.  
- Add reviewer network analysis to detect coordinated spam campaigns.  
- Support multilingual reviews.  
- Improve explainability (feature importance, attention heatmaps).  
- Scale deployment with a real database and REST API.

## 11. Conclusion
TrustCheck demonstrates a complete pipeline for fake review detection with a transparent, user-facing interface. The system is simple enough to explain academically while still grounded in real-world research and industry trends. It serves as a strong baseline for future expansion.

---

## References
1. Nitin Jindal, Bing Liu. *Opinion Spam and Analysis.* WSDM 2008. https://www.cs.uic.edu/~liub/FBS/fake-reviews-1.html  
2. Myle Ott, Yejin Choi, Claire Cardie, Jeffrey T. Hancock. *Finding Deceptive Opinion Spam by Any Stretch of the Imagination.* ACL 2011. https://aclanthology.org/P11-1032/  
3. Arjun Mukherjee, Bing Liu, Junhui Wang, Natalie Glance, Nitin Jindal. *Detecting Group Review Spam.* WWW 2011. https://doi.org/10.1145/1963192.1963240  
4. Shebuti Rayana, Leman Akoglu. *Collective Opinion Spam Detection: Bridging Review Networks and Metadata.* KDD 2015. https://dblp.org/rec/conf/kdd/RayanaA15  
5. Jacob Devlin, Ming-Wei Chang, Kenton Lee, Kristina Toutanova. *BERT: Pre-training of Deep Bidirectional Transformers for Language Understanding.* arXiv 2018. https://arxiv.org/abs/1810.04805  
6. Yelp Open Dataset (official documentation). https://business.yelp.com/data/resources/open-dataset/
