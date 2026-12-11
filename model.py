#import libraries
from sklearn.model_selection import train_test_split
from tensorflow.keras import Sequential
from tensorflow.keras.layers import Dense
from tensorflow.keras.optimizers import Adam
import pandas as pd
import numpy as np

#import data
df = pd.read_csv('month_3_ann_student_performance_dataset_15000.csv')

#Features and target
features = ([
    'attendance_pct',
    'study_hours_per_week',
    'previous_score',
    'assignment_completion_pct',
    'internal_assessment_score',
    'participation_score'
])

X = df[features]
y = df['performance_category']

#One-hot Encoding for y
# One-hot Encoding
y_encoded = pd.get_dummies(y)

# Save actual class order
class_names = y_encoded.columns.tolist()

print("Class Order:", class_names)
print("Class Distribution:")
print(y.value_counts())

num_classes = y_encoded.shape[1]

#Train-Test-split
X_train, X_test, y_train, y_test = train_test_split(X, y_encoded, test_size=0.2, random_state=42)

#model
model = Sequential([
    Dense(64, activation='relu', input_shape=(X.shape[1],)),
    Dense(32, activation='relu'),
    Dense(16, activation='relu'),
    Dense(num_classes, activation='softmax')
])

#Compile
model.compile(optimizer=Adam(learning_rate=0.001), loss='categorical_crossentropy', metrics=['accuracy'])
print('\n---------------Successfully Compiled------------------\n')

#train
model.fit(X_train, y_train, epochs=50, batch_size=32)
print('\n---------------Successfully Trained-------------------\n')

#Evaluate
loss, accuracy = model.evaluate(X_test, y_test)
print(f'Test loss: {loss}')
print(f'Test Accuracy: {accuracy}')

#prediction
y_pred = model.predict(X_test)

# Convert one-hot encoded y_test and probability distributions y_pred to class labels
y_test_labels = np.argmax(y_test.values, axis=1)
y_pred_labels = np.argmax(y_pred, axis=1)

from sklearn.metrics import accuracy_score, precision_score, roc_auc_score, r2_score, confusion_matrix
acc = accuracy_score(y_test_labels,y_pred_labels)
precision = precision_score(y_test_labels,y_pred_labels, average='weighted')
Roc_Auc = roc_auc_score(y_test_labels,y_pred, multi_class='ovr')
r2 = r2_score(y_test_labels,y_pred_labels)
confusion = confusion_matrix(y_test_labels,y_pred_labels)


print(f'\nAccuracy:{acc}')
print(f'Precision:{precision}')
print(f'ROC-AUC:{Roc_Auc}')
print(f'r2_score:{r2}')
print(f'Confusion_matrix:{confusion}')

import json

# Save trained model
model.save('performance_model.keras')

# Save class names
with open('performance_classes.json', 'w') as f:
    json.dump(class_names, f)

print("\n===Model Save Successfully as 'performance_model.keras'===")