import joblib

# Load the model
with open('crop.pkl', 'rb') as file:
    model = joblib.load(file)

# Print model type
print("Model type:", type(model))

# If it's a scikit-learn model, show its parameters
if hasattr(model, 'get_params'):
    print("\nModel Parameters:")
    print(model.get_params())
