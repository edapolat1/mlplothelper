import matplotlib.pyplot as plt

from mlplothelper.plotters.base import BasePlotter


class PredictionPlotter(BasePlotter):
    """
    Creates an actual vs predicted plot for regression results.
    """

    def plot(self, y_true, y_pred, save_path=None, show=True):
       """
       Plots actual values against predicted values.
       """

       self.notify("Actual vs predicted plot started.")
  
       plt.figure(figsize=(6, 5))

       # Create scatter plot
       plt.scatter(y_true, y_pred)
 
       plt.title("Actual vs Predicted")
       plt.xlabel("Actual Values")
       plt.ylabel("Predicted Values")

    # Draw reference line
       min_value = min(min(y_true), min(y_pred))
       max_value = max(max(y_true), max(y_pred))

       plt.plot(
           [min_value, max_value],
           [min_value, max_value]
       )

       plt.tight_layout()

       if save_path is not None:
           plt.savefig(save_path)
           self.notify(f"Plot saved to {save_path}.")

       if show:
           plt.show()

       plt.close()

       self.notify("Actual vs predicted plot finished.")

       return {
           "actual": y_true,
           "predicted": y_pred
       }