# Curriculum-Industry Skill Feature Store Using Feast

## Student Details
- **Name:** M.ABHINAV BOBY VARDHAN
- **Register Number:** 231FA04D35
- **Section:** 9
- **GitHub:** https://github.com/abhinavboby
- **Repository:** https://github.com/abhinavboby/213FA04D35-MLOPS-FEAST-SKILLGAP

## Problem Statement
CSE graduates can have a gap between curriculum skills and industry expectations. This project converts the supplied CSE Graduate Skill Gap Dataset into a Feast-based feature store and uses the retrieved features in a simple machine-learning model to predict the skill-gap category.

## Dataset
The supplied dataset contains **100 records and 17 columns**.

**Columns:** Student_ID, Gender, Graduation_Year, Programming_Score, Database_Score, Problem_Solving_Score, Communication_Score, Cloud_Score, Teamwork_Score, Aptitude_Score, Industry_Training, Internship, Projects_Completed, Industry_Requirement_Score, Overall_Skill_Score, Skill_Gap_Score, Skill_Gap_Category.

**Target:** `Skill_Gap_Category`.

## Feature Engineering
| Feature | Meaning |
|---|---|
| graduation_year | Student graduation year |
| gender_encoded | Gender represented numerically |
| programming_score | Programming skill score |
| database_score | Database skill score |
| problem_solving_score | Problem-solving score |
| communication_score | Communication score |
| cloud_score | Cloud skill score |
| teamwork_score | Teamwork score |
| aptitude_score | Aptitude score |
| industry_training_encoded | Industry training: Yes=1, No=0 |
| internship_encoded | Internship: Yes=1, No=0 |
| projects_completed | Completed projects |
| industry_requirement_score | Industry requirement score |
| overall_skill_score | Overall skill score |

## Feast Entity
The entity is **student** and the join key is **student_id**.

## Feast Architecture
```text
Original Dataset
       ↓
Feature Engineering
       ↓
Parquet Offline Data
       ↓
Feast FeatureView
       ↓
 ┌─────────────────────┐
 ↓                     ↓
Historical Features   Materialization
 ↓                     ↓
Model Training       Online Store
                         ↓
                  Online Retrieval
                         ↓
                      Prediction
```

See `screenshots/07_feast_architecture.png`.

## Implementation
- **Entity:** `student` using `student_id`.
- **Data source:** Feast `FileSource` backed by Parquet.
- **FeatureView:** `cse_graduate_features`.
- **Historical retrieval:** `get_historical_features()`.
- **Model:** Decision Tree Classifier, max depth 4, random state 42.
- **Materialization:** Feast materializes offline features into SQLite.
- **Online retrieval:** `get_online_features()`.

## Results
- Dataset records: **100**
- Dataset columns: **17**
- Training records: **80**
- Testing records: **20**
- Model accuracy: **55.00%**
- Final prediction for **CSE1001:** **Low**

Screenshots are provided in the `screenshots/` folder.

## Required Analysis
### 1. What is the entity?
`student`, with `student_id` as the join key.

### 2. List the features stored in the FeatureView.
The FeatureView stores graduation year, encoded gender, programming, database, problem-solving, communication, cloud, teamwork, aptitude, encoded industry training, encoded internship, projects completed, industry requirement score and overall skill score.

### 3. Explain how one feature was calculated.
`industry_training_encoded` maps `Yes` to 1 and `No` to 0.

### 4. Difference between original dataset and feature dataset?
The original dataset contains the complete student records and target fields. The feature dataset contains the engineered features required by Feast, together with entity and event timestamps; the target is kept separately for model training.

### 5. Purpose of offline store?
It keeps historical feature data for training and point-in-time historical retrieval.

### 6. Purpose of online store?
It provides fast access to materialized feature values during prediction.

### 7. Purpose of `feast apply`?
It registers and updates the Feast entities, data sources and FeatureViews in the registry.

### 8. What does materialization do?
It copies feature values from the offline source into the online store.

### 9. Advantage of Feast retrieval?
It keeps feature definitions consistent between training and prediction and reduces duplicated feature-calculation logic.

### 10. Two limitations of the current dataset.
1. Only 100 student records are available, limiting generalization.
2. The dataset does not contain every possible current industry skill, tool, certification or job-specific requirement.

### 11. Two improvements.
1. Add regularly updated curriculum, internship, job-description and industry-demand evidence.
2. Add time-aware feature versions and production monitoring for feature quality and model performance.

## Files
```text
README.md
CSE_Graduate_Skill_Gap_Dataset.csv
feature_store.yaml
features.py
requirements.txt
notebook/CSE_Graduate_Feast_59_Codes_Colab.ipynb
data/cse_graduate_features.csv
results/model_results.csv
results/confusion_matrix.csv
results/online_prediction.csv
screenshots/
```

## Google Colab
Open `notebook/CSE_Graduate_Feast_59_Codes_Colab.ipynb` in Google Colab and run all cells from top to bottom. The notebook creates the Parquet file in Colab and performs the complete Feast workflow.

## GitHub
Repository: https://github.com/abhinavboby/213FA04D35-MLOPS-FEAST-SKILLGAP
