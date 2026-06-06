from mlplothelper.plotters.classification import ConfusionMatrixPlotter
from mlplothelper.plotters.feature import FeatureImportancePlotter
from mlplothelper.plotters.regression import PredictionPlotter


class PlotterFactory:
    """
    Factory class for creating different plotter objects.
    """

    @staticmethod
    def create_plotter(plotter_type):
        """
        Creates a plotter object according to the selected plotter type.
        """

        if plotter_type == "confusion_matrix":
            return ConfusionMatrixPlotter()

        elif plotter_type == "feature_importance":
            return FeatureImportancePlotter()

        elif plotter_type == "prediction":
            return PredictionPlotter()

        else:
            raise ValueError("Invalid plotter type")