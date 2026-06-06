import numpy as np
import matplotlib.pyplot as plt

from mlplothelper.plotters.base import BasePlotter


class ConfusionMatrixPlotter(BasePlotter):
    """
    Creates a confusion matrix plot for classification results.
    """

    def _calculate_confusion_matrix(self, y_true, y_pred):
        """
        Calculates a simple confusion matrix from true and predicted labels.
        """

        # Get all unique labels
        labels = sorted(list(set(y_true) | set(y_pred)))

        # Create empty matrix
        matrix = np.zeros((len(labels), len(labels)), dtype=int)

        # Fill matrix
        for true_value, predicted_value in zip(y_true, y_pred):

            true_index = labels.index(true_value)
            predicted_index = labels.index(predicted_value)

            matrix[true_index][predicted_index] += 1

        return matrix, labels
    
    def plot(self, y_true, y_pred, save_path=None, show=True):
        """
        Plots and optionally saves the confusion matrix.
        """

        self.notify("Confusion matrix plot started.")

        matrix, labels = self._calculate_confusion_matrix(y_true, y_pred)

        plt.figure(figsize=(6, 5))
        plt.imshow(matrix)

        plt.title("Confusion Matrix")
        plt.xlabel("Predicted Label")
        plt.ylabel("True Label")

        plt.xticks(range(len(labels)), labels)
        plt.yticks(range(len(labels)), labels)

        # Write numbers inside the cells
        for i in range(len(labels)):
            for j in range(len(labels)):
                plt.text(j, i, matrix[i][j], ha="center", va="center")

        plt.colorbar()
        plt.tight_layout()

        if save_path is not None:
            plt.savefig(save_path)
            self.notify(f"Plot saved to {save_path}.")

        if show:
            plt.show()

        plt.close()

        self.notify("Confusion matrix plot finished.")

        return matrix
