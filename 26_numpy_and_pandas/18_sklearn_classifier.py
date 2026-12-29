"""Train and test a classifier with scikit-learn."""

from sklearn.datasets import load_iris
from sklearn.ensemble import RandomForestClassifier
from sklearn.model_selection import train_test_split

iris = load_iris()
x_train, x_test, y_train, y_test = train_test_split(
    iris.data, iris.target, random_state=1, stratify=iris.target)

model = RandomForestClassifier(random_state=1).fit(x_train, y_train)
print(f"accuracy: {model.score(x_test, y_test):.2f}")

for name, weight in zip(iris.feature_names, model.feature_importances_):
    print(f"{name:<18}{'#' * round(weight * 40)}")
