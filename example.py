from mlplothelper import (
    PlotterFactory,
    ConsoleLoggerObserver,
    VisualizationPipeline
)


# Create observer
logger = ConsoleLoggerObserver()


# Create plotters with factory
confusion_plotter = PlotterFactory.create_plotter("confusion_matrix")
feature_plotter = PlotterFactory.create_plotter("feature_importance")
prediction_plotter = PlotterFactory.create_plotter("prediction")


# Add observer to plotters
confusion_plotter.add_observer(logger)
feature_plotter.add_observer(logger)
prediction_plotter.add_observer(logger)


# Classification example data
y_true = [1, 0, 1, 1, 0, 1, 0]
y_pred = [1, 0, 0, 1, 1, 1, 0]


# Feature importance example data
features = ["age", "salary", "experience", "education"]
importances = [0.20, 0.35, 0.30, 0.15]


# Regression example data
actual_values = [100, 120, 150, 180, 200]
predicted_values = [95, 125, 148, 175, 210]


# Create visualization pipeline
pipeline = VisualizationPipeline([

    {
        "plotter": confusion_plotter,
        "args": [y_true, y_pred],
        "kwargs": {
            "save_path": "confusion_matrix.png"
        }
    },

    {
        "plotter": feature_plotter,
        "args": [features, importances],
        "kwargs": {
            "save_path": "feature_importance.png"
        }
    },

    {
        "plotter": prediction_plotter,
        "args": [actual_values, predicted_values],
        "kwargs": {
            "save_path": "actual_vs_predicted.png"
        }
    }

])


# Run all plots
results = pipeline.run()


print("\nPipeline Results:")
for result in results:
    print(result)
    
    
from mlplothelper import (
    compose_functions,
    apply_to_labels,
    normalize_values
)


# Functional programming example
def add_prefix(label):
    return "Label_" + str(label)


def make_upper(text):
    return text.upper()


label_function = compose_functions([
    add_prefix,
    make_upper
])


functional_result = label_function("class_1")

print("\nFunctional Programming Result:")
print(functional_result)


upper_labels = apply_to_labels(
    ["class_0", "class_1", "class_2"],
    lambda label: label.upper()
)

print("\nMapped Labels:")
print(upper_labels)


normalized_importances = normalize_values([20, 35, 30, 15])

print("\nNormalized Values:")
print(normalized_importances)    

from mlplothelper import ParallelPlotRunner


# Parallel plot jobs example
parallel_jobs = [

    {
        "plotter": confusion_plotter,
        "args": [y_true, y_pred],
        "kwargs": {
            "save_path": "parallel_confusion_matrix.png",
            "show": False
        }
    },

    {
        "plotter": feature_plotter,
        "args": [features, importances],
        "kwargs": {
            "save_path": "parallel_feature_importance.png",
            "show": False
        }
    }

]


parallel_results = ParallelPlotRunner.run_jobs(parallel_jobs)


print("\nParallel Plot Results:")
for result in parallel_results:
    print(result)
    
from mlplothelper import RecursiveConfigParser


# Recursive config parser example
plot_config = {

    "title": {
        "text": "Model Results",
        "font": {
            "size": 14,
            "weight": "bold"
        }
    },

    "axis": {
        "x": {
            "label": "Actual"
        },
        "y": {
            "label": "Predicted"
        }
    }

}


flattened_config = RecursiveConfigParser.flatten(plot_config)


print("\nFlattened Plot Config:")
print(flattened_config)    
    