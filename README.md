# MLPlotHelper

MLPlotHelper is a Python machine learning visualization library.
The main purpose of this project is to create simple and useful plots for machine learning results. 
The library can create a confusion matrix plot, a feature importance plot, and an actual vs predicted plot.
This project was developed for the YZM1022 Advanced Programming course project.



## What Does This Library Do?

MLPlotHelper helps users visualize machine learning results.

It supports:

- Confusion matrix plotting
- Feature importance plotting
- Actual vs predicted plotting for regression
- Factory-based plotter creation
- Observer-based plot logging
- Visualization pipeline
- Functional programming examples
- Parallel plot execution
- Recursive configuration parsing



## Installation

First, open Anaconda Prompt or terminal in the project folder.

Then run:

   bash
pip install -e .

This installs the project as an editable Python package.
After installation, the library can be imported like this:
import mlplothelper
or:
from mlplothelper import PlotterFactory, VisualizationPipeline



## Requirements

This project uses:
numpy
matplotlib

You can install requirements with:
pip install -r requirements.txt



## Example Usage

from mlplothelper import (
    PlotterFactory,
    ConsoleLoggerObserver,
    VisualizationPipeline
)


# Create observer

logger = ConsoleLoggerObserver()



# Create plotters using factory

confusion_plotter = PlotterFactory.create_plotter("confusion_matrix")
feature_plotter = PlotterFactory.create_plotter("feature_importance")
prediction_plotter = PlotterFactory.create_plotter("prediction")



# Add observer to plotters

confusion_plotter.add_observer(logger)
feature_plotter.add_observer(logger)
prediction_plotter.add_observer(logger)



# Example data

y_true = [1, 0, 1, 1, 0, 1, 0]
y_pred = [1, 0, 0, 1, 1, 1, 0]

features = ["age", "salary", "experience", "education"]
importances = [0.20, 0.35, 0.30, 0.15]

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
print(results)



## Main Components

1. ConfusionMatrixPlotter:
This class creates a confusion matrix plot for classification results.
File location:
mlplothelper/plotters/classification.py

Example:

plotter = PlotterFactory.create_plotter("confusion_matrix")

plotter.plot(
    y_true=[1, 0, 1, 1],
    y_pred=[1, 0, 0, 1],
    save_path="confusion_matrix.png"
)


2. FeatureImportancePlotter:
This class creates a bar chart for feature importance values.
File location:
mlplothelper/plotters/feature.py

Example:

plotter = PlotterFactory.create_plotter("feature_importance")

plotter.plot(
    features=["age", "salary", "experience"],
    importances=[0.2, 0.5, 0.3],
    save_path="feature_importance.png"
)


3. PredictionPlotter:
This class creates an actual vs predicted plot for regression results.
File location:
mlplothelper/plotters/regression.py

Example:

plotter = PlotterFactory.create_plotter("prediction")

plotter.plot(
    y_true=[100, 120, 150],
    y_pred=[95, 125, 148],
    save_path="actual_vs_predicted.png"
)


4. VisualizationPipeline:
The pipeline runs multiple visualization jobs in order.
File location:
mlplothelper/pipeline/visualization_pipeline.py

The pipeline makes the project more reusable because the user can put multiple plot jobs inside one structure.


5. ConsoleLoggerObserver:
This observer prints plot messages to the console.
File location:
mlplothelper/observers/plot_observer.py

Example output:

[Plot Log] Confusion matrix plot started.
[Plot Log] Plot saved to confusion_matrix.png.
[Plot Log] Confusion matrix plot finished.



## Design Pattern Used

1. Strategy Pattern
The Strategy Pattern is used in the plotter classes.
Examples:

ConfusionMatrixPlotter
FeatureImportancePlotter
PredictionPlotter

All of these classes have a plot() method, but each class creates a different type of plot.
This makes it easy to change the plotting strategy without changing the main code.

2. Factory Pattern
The Factory Pattern is used in:
mlplothelper/factory/plotter_factory.py

The user can create plotter objects with simple string values.
Example:

confusion_plotter = PlotterFactory.create_plotter("confusion_matrix")
feature_plotter = PlotterFactory.create_plotter("feature_importance")
prediction_plotter = PlotterFactory.create_plotter("prediction")

This makes the library easier to use.

3. Observer Pattern
The Observer Pattern is used in:
mlplothelper/observers/plot_observer.py

Plotter classes can notify observers when a plot starts, is saved, or is finished.
For example, ConsoleLoggerObserver prints plot event messages to the console.
This helps the user follow the plotting process.

4. Pipeline Architecture
Pipeline Architecture is used in:
mlplothelper/pipeline/visualization_pipeline.py

The visualization pipeline runs multiple plot jobs in order.
Example flow:

Input Data -> Plotter 1 -> Plotter 2 -> Plotter 3 -> Saved Plot Files



## Course Learning Outcomes

1. Object-Oriented Programming

Object-oriented programming is used in many parts of the project.
Examples:

BasePlotter
ConfusionMatrixPlotter
FeatureImportancePlotter
PredictionPlotter
PlotterFactory
ConsoleLoggerObserver
VisualizationPipeline

The plotter classes inherit from BasePlotter.

Example:
class ConfusionMatrixPlotter(BasePlotter):
    ...
This shows inheritance and polymorphism because all plotter classes use the plot() method but implement it differently.


2. Functional Programming

Functional programming is used in:
mlplothelper/utils/functional.py
This file includes:

compose_functions
apply_to_labels
normalize_values

In this file, I used:
higher-order functions
lambda
map
reduce
closure

Example:
label_function = compose_functions([
    add_prefix,
    make_upper
])
This combines multiple functions into one function.


3. Concurrency

Concurrency is used in:
mlplothelper/utils/concurrency.py

The ParallelPlotRunner class uses ThreadPoolExecutor.
It can run multiple plot jobs using threads.
Example:

parallel_results = ParallelPlotRunner.run_jobs(parallel_jobs)

This shows that multiple plot jobs can be handled with concurrency.


4. Recursion

Recursion is used in:
mlplothelper/utils/recursive_config.py

The RecursiveConfigParser class flattens nested plot configuration dictionaries.
Example:

config = {
    "title": {
        "font": {
            "size": 14
        }
    }
}

The result becomes:
{
    "title.font.size": 14
}

The function calls itself when it finds another dictionary inside the configuration.


5. SOLID Principles

This project follows SOLID principles in a simple way.

-Single Responsibility Principle
Each class has one main job.
Examples:

  ConfusionMatrixPlotter creates confusion matrix plots.
  FeatureImportancePlotter creates feature importance plots.
  PredictionPlotter creates actual vs predicted plots.
  PlotterFactory creates plotter objects.
  ConsoleLoggerObserver prints plot logs.
  VisualizationPipeline runs visualization jobs.
  
-Open/Closed Principle
New plotter classes can be added without changing the pipeline structure.
For example, a new ROCPlotter can be added later and used with the same pipeline idea.

-Dependency Inversion Principle
The pipeline depends on plotter behavior, not only on one specific plotter class.
Any object with a plot() method can be used in the pipeline.


6. Architectural and Design Patterns

This project uses:

Strategy Pattern
Factory Pattern
Observer Pattern
Pipeline Architecture

These patterns help the project stay organized, reusable, and easier to extend.


## Running Tests

This project includes simple unit tests for the main components.
To run the tests:

python -m pytest tests/test_basic.py

The tests check:

ConfusionMatrixPlotter
FeatureImportancePlotter
PredictionPlotter
PlotterFactory
RecursiveConfigParser

Expected result:
5 passed


## Example Output Files

When example.py is executed, the project creates plot image files such as:

confusion_matrix.png
feature_importance.png
actual_vs_predicted.png
parallel_confusion_matrix.png
parallel_feature_importance.png

The normal plots are shown in Spyder, and the parallel plots are saved as image files.


## Conclusion

The goal of the project is not to build a very complex visualization system, but to show clean Python code, reusable classes, design patterns, and advanced programming concepts in a simple machine learning visualization task.