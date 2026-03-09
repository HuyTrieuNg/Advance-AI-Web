from django.shortcuts import render
from django.http import JsonResponse
import numpy as np
import json
import os

BASE_DIR = os.path.dirname(os.path.abspath(__file__))
TRAIN_DIR = os.path.join(BASE_DIR, "train")

weights = np.load(os.path.join(TRAIN_DIR, "weights.npy"))
scaler_mean = np.load(os.path.join(TRAIN_DIR, "scaler_mean.npy"))
scaler_std = np.load(os.path.join(TRAIN_DIR, "scaler_std.npy"))

FEATURE_ORDER = ['age', 'sex', 'cp', 'trestbps', 'chol', 'fbs',
                 'restecg', 'thalach', 'exang', 'oldpeak', 'slope', 'ca', 'thal']


def sigmoid(z):
    return 1 / (1 + np.exp(-z))


def predict(features, weights):
    z = np.dot(features, weights)
    return sigmoid(z)


def home(request):
    return render(request, 'home.html')


def submit(request):
    if request.method == 'POST':
        body = json.loads(request.body)
        features = np.array([float(body[k]) for k in FEATURE_ORDER])
        features = (features - scaler_mean) / scaler_std
        features = np.insert(features, 0, 1.0)
        prob = predict(features, weights)
        result = 1 if prob >= 0.5 else 0
        return JsonResponse({'data': result})
    return JsonResponse({'error': 'Method not allowed'}, status=405)
