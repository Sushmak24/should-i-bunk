import pandas as pd
from sklearn.model_selection import train_test_split
from sklearn.tree import DecisionTreeClassifier
from sklearn.metrics import accuracy_score, classification_report

# Load dataset
df = pd.read_csv("attendance.csv")

# Normalize attendance status
df['Attendance_Status_Clean'] = df['Attendance_Status'].str.strip().str.lower()

# Define categories
present_statuses = ['present', 'late']
leave_statuses = ['excused', 'left early']
absent_statuses = ['absnt']

# Group by student
attendance_summary = df.groupby('Student_ID').agg(
    Total_Classes=('Attendance_Status_Clean', 'count'),
    Classes_Present=('Attendance_Status_Clean', lambda x: x.isin(present_statuses).sum()),
    Leaves_Taken=('Attendance_Status_Clean', lambda x: x.isin(leave_statuses).sum())
)

# Handle missing leaves
attendance_summary['Leaves_Taken'] = attendance_summary['Leaves_Taken'].fillna(0)

# Calculate effective attendance
attendance_summary['Effective_Total'] = attendance_summary['Total_Classes'] - attendance_summary['Leaves_Taken']
attendance_summary['Effective_Attendance%'] = (
    attendance_summary['Classes_Present'] / attendance_summary['Effective_Total']
) * 100

# Create target column
attendance_summary['Should_Bunk'] = attendance_summary['Effective_Attendance%'].apply(
    lambda x: 'No' if x < 75 else 'Yes'
)

print(attendance_summary.head())

# Define features (X) and target (y)
X = attendance_summary[["Effective_Attendance%", "Total_Classes", "Classes_Present", "Leaves_Taken"]]
y = attendance_summary["Should_Bunk"]

# Split into training and testing data
X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.2, random_state=42)

# Train the model
model = DecisionTreeClassifier()
model.fit(X_train, y_train)

# Evaluate the model
y_pred = model.predict(X_test)
print("\nModel Accuracy:", accuracy_score(y_test, y_pred))
print("\nClassification Report:\n", classification_report(y_test, y_pred))
# User input prediction
print("\n--- Check if YOU should bunk the class ---")

try:
    total_classes = int(input("Enter total number of classes: "))
    classes_present = int(input("Enter number of classes you attended: "))
    leaves_taken = int(input("Enter number of leaves taken (excused or left early): "))

    if total_classes <= 0 or classes_present > total_classes:
        print("Invalid input.")
    else:
        effective_total = total_classes - leaves_taken
        attendance_percent = (classes_present / effective_total) * 100
        user_input = [[attendance_percent, total_classes, classes_present, leaves_taken]]
        prediction = model.predict(user_input)

        print(f"\nYour effective attendance is {attendance_percent:.2f}%")
        print("Should you bunk the next class? →", prediction[0])

except ValueError:
    print("Please enter numbers only.")
