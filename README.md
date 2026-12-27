# 🚀 4TH QUBE Become A Pro — 20 End-to-End Kaggle AI Solutions

A comprehensive, leak-free, and reproducible end-to-end **Data Science, Machine Learning, Natural Language Processing, Computer Vision, Regression, and Time Series Forecasting** portfolio featuring **20 Kaggle competitions across 5 core domains**. All trained models and preprocessing artifacts are hosted on **Hugging Face Model Hub** and integrated into an interactive **4TH QUBE Become A Pro** Streamlit web application for live case analysis and real-time model inference.

---

## 🔗 Live Demo & Model Repository

* **🤗 Hugging Face Model Hub:** [mustafa-can-s-tech/4th-qube-become-a-pro](https://huggingface.co/mustafa-can-s-tech/4th-qube-become-a-pro)
* **🌐 Streamlit Web Application:** [Deployed via Streamlit Community Cloud](https://share.streamlit.io/user/mustafa-can-s-tech)

---

## 📂 Project Architecture & 20 Competitions

The repository and application are organized into **5 core domains** with **20 end-to-end Kaggle pipelines**:

### 1. 🎯 Tabular Classification (10 Projects)
* **#01 Titanic - Machine Learning from Disaster:** Leak-free survival classification using passenger demographics, ticket fares, and family dynamics (`Gradient Boosting` — **CV Accuracy: 85.41%**).
* **#02 Spaceship Titanic:** Interdimensional transport prediction based on passenger cabin location, cryosleep, and luxury spending (`Gradient Boosting` — **CV Accuracy: 81.05%**).
* **#03 Tabular Playground Series - Apr 2021:** Large-scale synthetic tabular survival classification optimized with gradient boosting and ticket prefix features (`HistGradientBoosting` — **CV Accuracy: 78.31%**).
* **#04 Forest Cover Type Prediction:** Multi-class cartographic forest cover classification from terrain elevation, slope, and soil type features (`Extra Trees` — **Val Accuracy: 88.62%**).
* **#05 Leaf Classification:** Botanical species identification across 99 classes combining margin, shape, and texture feature vectors (`Logistic Regression` — **CV Log Loss: 0.0252**).
* **#06 Don't Overfit! II:** High-dimensional binary classification on 300 continuous features using regularized L1 models to prevent overfitting (`Logistic Regression L1` — **CV ROC AUC: 0.8482**).
* **#07 Tabular Playground Series - Mar 2021:** High-cardinality categorical and continuous feature modeling using out-of-fold target encoding and boosting (`HistGradientBoosting` — **Val ROC AUC: 0.8919**).
* **#08 San Francisco Crime Classification:** Multi-class spatiotemporal crime category prediction across 39 classes using police district and coordinate features (`XGBClassifier` — **Val Log Loss: 2.2385**).
* **#09 Otto Group Product Classification Challenge:** Multi-class e-commerce product categorization across 9 classes using engineered count aggregations and XGBoost (`XGBClassifier` — **Val Log Loss: 0.4517**).
* **#10 Santander Customer Satisfaction:** Imbalanced banking customer satisfaction prediction leveraging feature selection and tuned tree ensembles (`XGBClassifier` — **CV ROC AUC: 0.8414**).

### 2. 💬 Natural Language Processing — NLP (3 Projects)
* **#11 Natural Language Processing with Disaster Tweets:** Real-time disaster tweet classification combining negation-aware lemmatization, TF-IDF, and Complement Naive Bayes (`Complement Naive Bayes` — **CV F1 Score: 0.7607**).
* **#12 Bag of Words Meets Bags of Popcorn:** IMDb movie review sentiment analysis trained on 100,000 labeled and unlabeled reviews (`Calibrated Linear SVC` — **CV ROC AUC: 0.9629**).
* **#13 Spooky Author Identification:** Stylometric authorship attribution distinguishing Poe, Lovecraft, and Shelley via punctuation frequencies and word/character TF-IDF (`Complement Naive Bayes` — **CV Log Loss: 0.3634**).

### 3. 👁️ Computer Vision — CV (1 Project)
* **#14 Digit Recognizer:** Handwritten digit recognition (0–9) using a data-augmented Convolutional Neural Network architecture (`CNN` — **Val Accuracy: 99.49%**).

### 4. 📈 Tabular Regression (4 Projects)
* **#15 TMDB Box Office Prediction:** Worldwide movie box office revenue forecasting combining studio metadata, cast counts, and SVD text embeddings (`XGBRegressor` — **CV RMSLE: 1.6830**).
* **#16 Mercedes-Benz Greener Manufacturing:** Vehicle testing bench duration regression utilizing target encoding and TruncatedSVD dimensionality reduction (`XGBRegressor` — **CV R2 Score: 0.5916**).
* **#17 Tabular Playground Series - Jan 2021:** Continuous multimodal target regression modeled with PCA components, KMeans distances, and tuned XGBoost (`XGBRegressor` — **Val RMSE: 0.6989**).
* **#18 New York City Taxi Trip Duration:** Urban trip duration forecasting integrating Haversine distances, bearing angles, and MiniBatchKMeans spatial clusters (`XGBRegressor` — **Val RMSLE: 0.2890**).

### 5. ⏳ Time Series Forecasting (2 Projects)
* **#19 Bike Sharing Demand:** Hourly bike rental demand forecasting using cyclical time transformations, rush-hour indicators, and weather comfort indices (`XGBRegressor` — **Val RMSLE: 0.2880**).
* **#20 Store Sales - Time Series Forecasting:** Multi-store retail sales forecasting leveraging 16-day horizon lag features, rolling statistics, oil prices, and payday signals (`XGBRegressor` — **Val RMSLE: 0.4059**).

---

## 🛠️ Tech Stack

* **Programming & Data Manipulation:** Python, NumPy, Pandas, SciPy
* **Machine Learning & Dimensionality Reduction:** Scikit-Learn, XGBoost, LightGBM, CatBoost
* **Deep Learning & Computer Vision:** TensorFlow / Keras, Pillow
* **Natural Language Processing:** NLTK, spaCy, WordCloud, TF-IDF / Count Vectorizers
* **Time Series Analysis:** Statsmodels
* **Visualization & Deployment:** Matplotlib, Seaborn, Streamlit, Hugging Face Hub

---

## ⚙️ Local Installation & Usage

1. **Clone the repository:**
   ```bash
   git clone https://github.com/mustafa-can-s-tech
   cd 4th-qube-become-a-pro-app.git
   ```

2. **Install dependencies:**
   ```bash
   pip install -r requirements.txt
   ```

3. **Run the Streamlit application:**
   ```bash
   streamlit run app.py
   ```
   *(Note: Pre-trained models and helper artifacts are automatically fetched and cached on demand from Hugging Face Model Hub.)*

---

## 📜 License
This project is licensed under the **Creative Commons Attribution-NonCommercial-NoDerivatives 4.0 International License (CC BY-NC-ND 4.0)**.  
See the [LICENSE](LICENSE.md) file or view the full legal code at: `https://creativecommons.org/licenses/by-nc-nd/4.0/legalcode.en`

---

## 👨‍💻 Author & Connections
**Mustafa Can Seyhan**
* **GitHub:** https://github.com/mustafa-can-s-tech
* **LinkedIn:** https://www.linkedin.com/in/mustafa-can-s-tech
* **Kaggle:** https://www.kaggle.com/mustafacanseyhan
* **Hugging Face:** https://huggingface.co/mustafa-can-s-tech
* **Streamlit:** https://share.streamlit.io/user/mustafa-can-s-tech
* **Medium:** https://medium.com/@mustafa-can-s-tech
