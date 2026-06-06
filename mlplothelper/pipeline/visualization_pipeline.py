class VisualizationPipeline:
    """
    Runs multiple visualization jobs in order.
    """

    def __init__(self, jobs):
        """
        Stores visualization jobs.

        Each job should be a dictionary with:
        - plotter
        - args
        - kwargs
        """

        self.jobs = jobs

    def run(self):
        """
        Runs all visualization jobs one by one.
        """

        results = []

        for job in self.jobs:

            plotter = job["plotter"]
            args = job.get("args", [])
            kwargs = job.get("kwargs", {})

            result = plotter.plot(*args, **kwargs)

            results.append(result)

        return results
    