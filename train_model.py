import pandas as pd
from sklearn.linear_model import LinearRegression
from sklearn.model_selection import train_test_split
import joblib

if __name__ == "__main__":
	# Load and clean data
	df = pd.read_csv("student_info.csv")
	df2 = df.fillna(df.mean(numeric_only=True))
	X = df2.drop("student_marks", axis="columns")
	y = df2.drop("study_hours", axis="columns")
	# Train/test split
	X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.2, random_state=51)
	# Train model
	lr = LinearRegression()
	lr.fit(X_train, y_train)
	# Save PKL
	joblib.dump(lr, "Student_mark_prediction_model.pkl")
	print("Saved: Student_mark_prediction_model.pkl")

