from core.ml_model.predictor import predict_stress_level

# Example test input (10 answers for q1–q10)
sample_input = [4, 4, 2, 3, 3, 2, 3, 3, 5, 2]

result = predict_stress_level(sample_input)
print("Predicted Stress:", result)
