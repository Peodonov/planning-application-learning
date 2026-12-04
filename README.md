# planning-application-learning
**Goal:** Build a machine learning model to predict approval/refusal outcomes and decision time using publically available data of national planning applications.

**Skills:** Python, pandas, scikit-learn, Streamlit

### Outline
- Performed basic statistical analysis of the data and determine relevant features which can be used to predict outcomes (Housing_project_analysis.ipynb)
- Used Term Frequency-Inverse Document Frequency (TF-IDF) to transform the development descriptions into ML readable information.
- Performed logistic and linear regression to predict approval/refusal and decision time using development descriptions.
- Created a Streamlit app which enables a user to input a new development description and produces a prediction of the probability of approval and time for decision to be reached.


### To Run
Launch the application using: python -m streamlit run main_app.py


### Future Work
- Explore different ML algorithms and study quantifiers of model accuracy for different features (Housing_project_ML.ipynb)
- Display which terms in the development description are influencing the decision outcome.
- Include inforamtion about errors
- (Advanced) Develop LLM to ascertain semantic information about the development description beyond simply finding keywords... maybe make suggestions on how to improve application?
