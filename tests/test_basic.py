from mlplothelper import (
    PlotterFactory,
    ConfusionMatrixPlotter,
    FeatureImportancePlotter,
    PredictionPlotter,
    RecursiveConfigParser
)


# Test confusion matrix calculation
def test_confusion_matrix_plotter():

    plotter = ConfusionMatrixPlotter()

    y_true = [1, 0, 1, 1, 0]
    y_pred = [1, 0, 0, 1, 1]

    matrix = plotter.plot(
        y_true,
        y_pred,
        show=False
    )

    assert matrix.shape == (2, 2)
    assert matrix.sum() == 5


# Test feature importance plotter
def test_feature_importance_plotter():

    plotter = FeatureImportancePlotter()

    features = ["age", "salary"]
    importances = [0.4, 0.6]

    result = plotter.plot(
        features,
        importances,
        show=False
    )

    assert result["age"] == 0.4
    assert result["salary"] == 0.6


# Test prediction plotter
def test_prediction_plotter():

    plotter = PredictionPlotter()

    y_true = [100, 120, 150]
    y_pred = [95, 125, 148]

    result = plotter.plot(
        y_true,
        y_pred,
        show=False
    )

    assert result["actual"] == y_true
    assert result["predicted"] == y_pred


# Test factory pattern
def test_plotter_factory():

    confusion_plotter = PlotterFactory.create_plotter("confusion_matrix")
    feature_plotter = PlotterFactory.create_plotter("feature_importance")
    prediction_plotter = PlotterFactory.create_plotter("prediction")

    assert isinstance(confusion_plotter, ConfusionMatrixPlotter)
    assert isinstance(feature_plotter, FeatureImportancePlotter)
    assert isinstance(prediction_plotter, PredictionPlotter)


# Test recursion utility
def test_recursive_config_parser():

    config = {
        "title": {
            "font": {
                "size": 14
            }
        }
    }

    result = RecursiveConfigParser.flatten(config)

    assert result["title.font.size"] == 14