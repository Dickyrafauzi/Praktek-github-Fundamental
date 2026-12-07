experiments = {
    "EXP-01": {"model": "Random Forest", "params": (100, 10), "accuracy": 0.82},
    "EXP-02": {"model": "XGBoost", "params": (200, 6), "accuracy": 0.89},
    "EXP-03": {"model": "LightGBM", "params": (150, 8), "accuracy": 0.87}
}

#task1
experiments.update({"EXP-04": {"model": "CatBoost", "params": (300, 7), "accuracy": 0.91}})

#task2
experiments.get("accuracy")
print(experiments.get("EXP-05", "Cek EXP-05: Eksperimen tidak ditemukan"))  # Output: Cek EXP-05: Eksperimen tidak ditemukan

#task3
for exp_id, exp_details in experiments.items():
    print(f"Experiment ID: {exp_id}")
    for key, value in exp_details.items():
        print(f"  {key}: {value}")
        best_experiment = max(experiments.items(), key=lambda x: x[1]["accuracy"])
print(f"Best Experiment: {best_experiment[0]} with accuracy {best_experiment[1]['accuracy']}")  # Output: Best Experiment: EXP-04 with accuracy 0.91
