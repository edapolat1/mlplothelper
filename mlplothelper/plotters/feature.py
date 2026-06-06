import matplotlib.pyplot as plt

from mlplothelper.plotters.base import BasePlotter


class FeatureImportancePlotter(BasePlotter):
    """
    Creates a bar chart for feature importance values.
    """

    def plot(self, features, importances, save_path=None, show=True):
       """
       Plots feature names and their importance values.
       """

       self.notify("Feature importance plot started.")

       plt.figure(figsize=(7, 5))

       # Create bar chart
       plt.bar(features, importances)

       plt.title("Feature Importance")
       plt.xlabel("Features")
       plt.ylabel("Importance")
 
       plt.xticks(rotation=30)
       plt.tight_layout()

       if save_path is not None:
           plt.savefig(save_path)
           self.notify(f"Plot saved to {save_path}.")

       if show:
           plt.show()

       plt.close()

       self.notify("Feature importance plot finished.")

       return dict(zip(features, importances))