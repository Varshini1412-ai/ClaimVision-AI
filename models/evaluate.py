from statistics import mean
from time import perf_counter

from sklearn.metrics import accuracy_score, precision_recall_fscore_support


def evaluate_model(model_name, predict_fn, dataset, repeats=3):
    """
    dataset items look like:
    {"image_path": "images/car_01.jpg", "label": "moderate"}
    predict_fn(model_name, image_path) returns a predicted label.
    """
    actual = []
    predicted = []
    response_times = []
    consistency_scores = []

    for item in dataset:
        guesses = []

        for _ in range(repeats):
            started = perf_counter()
            guess = predict_fn(model_name, item["image_path"])
            response_times.append(perf_counter() - started)
            guesses.append(guess)

        actual.append(item["label"])
        predicted.append(max(set(guesses), key=guesses.count))
        consistency_scores.append(
            max(guesses.count(label) for label in set(guesses)) / len(guesses)
        )

    precision, recall, f1, _ = precision_recall_fscore_support(
        actual,
        predicted,
        average="macro",
        zero_division=0,
    )

    return {
        "model": model_name,
        "accuracy": accuracy_score(actual, predicted),
        "precision_macro": precision,
        "recall_macro": recall,
        "f1_macro": f1,
        "response_time_sec_mean": mean(response_times),
        "consistency": mean(consistency_scores),
    }
