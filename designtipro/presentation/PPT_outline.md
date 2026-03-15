# TrustCheck PPT Outline

1. Title Slide  
   - Project title, team members, course

2. Problem Statement  
   - Impact of fake reviews

3. Motivation  
   - Consumer trust + fairness for sellers

4. Literature Review  
   - Jindal & Liu (2008)  
   - Ott et al. (2011)  
   - Mukherjee et al. (2011)  
   - Rayana & Akoglu (2015)  
   - BERT (2018)

5. Proposed Solution  
   - Independent review analyzer  
   - Trust score for users

6. System Architecture  
   - Diagram of pipeline and UI

7. Algorithm  
   - TF-IDF + Logistic Regression  
   - Extra features + trust score

8. Implementation  
   - Dataset, preprocessing, training, Flask app

9. Results & Performance  
   - Accuracy, confusion matrix screenshot

10. Demo Flow  
   - Show app, submit review, view result

11. Future Improvements  
   - Transformer models, network analysis

12. Conclusion  
   - Summary and impact



source .venv/bin/activate
python backend/seed.py
python backend/model/train.py
python backend/app.py
