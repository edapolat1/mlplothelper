class PlotObserver:
    """
    Base observer class for plot events.
    """

    def update(self, message):
        """
        Receives plot event messages.
        """
        pass


class ConsoleLoggerObserver(PlotObserver):
    """
    Observer class that prints plot event messages to the console.
    """

    def update(self, message):
        """
        Prints the received message.
        """

        print(f"[Plot Log] {message}")