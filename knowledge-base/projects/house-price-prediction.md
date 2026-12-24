# House Price Prediction (Kaggle)

Regression models that predict house sale prices for Kaggle's House Prices competition. The training data has 1,460 houses. The score is RMSE on the logarithm of the price, and lower is better.

## Result

The first Kaggle submission scored 0.163 and the final one scored 0.149.

## How the score improved

These scores are on a validation set of 20% of the houses:

- Baseline, guessing the median price of $165,000 for every house: 0.432
- Linear regression with overall quality, year built and living area: 0.246
- Training on the log of the price instead of the price: 0.187
- Adding garage size and basement area: 0.174
- Adding the neighbourhood with one-hot encoding: 0.160
- Adding kitchen quality: 0.156
- Adding degree 2 polynomial features: 0.153

## Overfitting

With degree 5 polynomial features, the training score improved to 0.123 but the validation score jumped to 3.079. The model had memorised the training houses. Ridge and Lasso regularisation were tested as ways to control this.

## Choosing the final model

Plain linear, polynomial, Ridge and Lasso models were compared with 5-fold cross-validation, because a single validation split can be lucky or unlucky. The final model had the best average, 0.148, and also varied the least between folds.

## Preventing data leakage

Median imputation, scaling, polynomial features, one-hot encoding and the model are all in one scikit-learn pipeline. In every fold, each step learns only from the training part, so nothing leaks from the validation part.

## Tools

Python, pandas, NumPy and scikit-learn.
