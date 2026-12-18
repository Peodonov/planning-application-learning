# planning-application-learning
**Goal:** Build a machine learning model to predict approval/refusal outcomes and decision time using publically available data of national planning applications.

**Skills:** Python, pandas, scikit-learn, Streamlit

### Outline
- Studied planning applications (All planning permission applications: Commercial/residential developments, individual houses, domestic extensions, large-scale residential developments, etc).
- We filtered for applications which recieved a recorded approval or refusal decision, neglecting withdrawn applications or applications for extensions of planning permission. 
- Performed basic statistical analysis of the data and determine relevant features which can be used to predict outcomes (Housing_project_analysis.ipynb)
- Used Term Frequency-Inverse Document Frequency (TF-IDF) to transform the development descriptions into ML readable information.
- Performed logistic and linear regression to predict approval/refusal and decision time using development descriptions.
- Created a Streamlit app which enables a user to input a new development description and produces a prediction of the probability of approval and time for decision to be reached.


### To install
```bash
git clone https://github.com/Peodonov/planning-application-learning.git
cd planning-application-learning
uv sync --locked
```
### To install
```bash
uv run streamlit run main_app.py
```



main.py and main_reg.py produce models for classification and regression which are saved in models folder.
main_app.py launches the application allowing the dev_description to be inputted. This text is then transformed by TF-IDF and the model is used to perform predictions.


### Future Work
- Add requirements.txt/pyproject.toml with dependencies. Eventually a dependency lockfile managed by uv


- Explore different ML algorithms and study quantifiers of model accuracy for different features (Housing_project_ML.ipynb)
- Display which terms in the development description are influencing the decision outcome.
- Include inforamtion about errors
- (Advanced) Develop LLM to ascertain semantic information about the development description beyond simply finding keywords... maybe make suggestions on how to improve application?
