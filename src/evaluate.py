from sklearn.metrics import (
    accuracy_score,
    roc_auc_score,
    brier_score_loss,
    log_loss
)


def evaluate_model(model, X_test, y_test):

    y_prob = model.predict_proba(X_test)[:, 1]
    y_pred = model.predict(X_test)

    return {
        "Accuracy": accuracy_score(y_test, y_pred),
        "ROC-AUC": roc_auc_score(y_test, y_prob),
        "Brier score": brier_score_loss(y_test, y_prob),
        "Log loss": log_loss(y_test, y_prob)
    }