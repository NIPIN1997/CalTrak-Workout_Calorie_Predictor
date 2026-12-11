# CalTrak
A web application that predicts the calories burned during a workout session based on several parameters.
## Data
The columns of the dataset are: 
1. **Age** - Age of person
2. **Gender** - Gender of person(Male or Female)
3. **Weight (kg)** - Weight in kilograms
4. **Height (m)** - Height in metres
5. **Max_BPM** - Maximum heart rate during the workout session
6. **Avg_BPM** - Average heart rate during the workout session
7. **Resting_BPM** - Heart rate at rest before workout
8. **Session_Duration (hours)** - Duration of the workout session in hours
9. **Calories_Burned** - Total calories burned during each session
10. **Workout_Type** - Type of workout performed
11. **Fat_Percentage** - Body fat percentage of the member
12. **Water_Intake (liters)** - Daily water intake during workouts in liters
13. **Workout_Frequency (days/week)** - Number of workout sessions per week
14. **Experience_Level** - Level of experience from beginner(1) to expert(3)
15. **BMI** - Body Mass Index, calculated from height and weight
## Preprocessing
1. Checking for missing values. No missing values were identified in the dataset.
2. Checking for outliers. Outliers were identified in the Weight and BMI column. These outliers were removed.
3. Checking for skewness. The Weight column was slightly positively skewed and Fat_Percentage column was slightly negatively skewed. Square root transformation was applied to the Weight column and square transformation was applied to the Fat_Percentage column.
4. One hot encoding was applied to the Gender and Workout_Type column.
5. Irrelevant columns were removed from the dataset.
6. The dataset was scaled using StandardScaler.
## Model Training
An Artificial Neural Network was trained on the dataset. The model achieved a R2 score of 97.82%.
## Saving
The trained model, scaler and column list was saved.
## User Interface
A user interface for this application was created using Streamlit.
## Docker Deployment
The project is containerized using a root Dockerfile
### Build the image
```bash
docker build -t caltrak .
```
### Run the container
```bash
docker run -d --name caltrak -p 8501:8501 caltrak
```
