from abc import ABC, abstractmethod


class BasePlotter(ABC):
    """
    Abstract base class for all plotter classes.
    Every plotter must implement the plot method.
    """

    def __init__(self):
        """
        Creates an empty observer list.
        """

        self.observers = []

    def add_observer(self, observer):
        """
        Adds a new observer to the plotter.
        """

        self.observers.append(observer)

    def notify(self, message):
        """
        Sends a message to all observers.
        """

        for observer in self.observers:
            observer.update(message)

    @abstractmethod
    def plot(self, *args, **kwargs):
        """
        Creates a plot.
        """
        pass